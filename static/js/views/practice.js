import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { createSpeechRecognizer, isSpeechRecognitionSupported, speakText, stopSpeaking } from "../speech.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function shuffleWords(sentence) {
  const words = sentence.replace(/([.,?!;:])/g, " $1").trim().split(/\s+/).filter(Boolean);
  const arr = words.map((w, idx) => ({ w, id: idx }));
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

export async function renderPractice(root, ctx) {
  const { data, params = {}, navigate, toast, refresh } = ctx;
  const lang = data.language;
  const settings = data.settings;
  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  let ttsRate = Number(settings.tts_rate || 1.0);

  let mode = params.practiceMode || "typing"; // typing | builder | dictation | cloze | speaking
  let queueMode = params.mode || (params.topicId ? "topic" : "mixed");
  let topicId = params.topicId || "";

  root.innerHTML = `<div class="loading-state"><div class="spinner"></div><p>Подбираем упражнения...</p></div>`;
  const qRes = await api.getPracticeQueue({ lang, topicId, mode: queueMode, limit: 15 });
  const items = qRes.items || [];

  if (!items.length) {
    root.innerHTML = `
      <div class="practice-container">
        <div class="card empty-card">
          <h2>Отлично! Очередь упражнений пуста</h2>
          <p>${queueMode === "weak_spots" ? "У вас нет активных ошибок для отработки!" : "Выберите тему в разделе Курсы или загрузите свой материал."}</p>
          <div style="display:flex; gap:10px; justify-content:center; margin-top:16px;">
            <button class="btn primary" id="go-courses">Открыть курсы</button>
            <button class="btn secondary" id="go-mixed">Общий микс фраз</button>
          </div>
        </div>
      </div>`;
    root.querySelector("#go-courses")?.addEventListener("click", () => navigate("courses"));
    root.querySelector("#go-mixed")?.addEventListener("click", () => navigate("practice", { mode: "mixed" }));
    return;
  }

  let idx = 0;
  let checkedResult = null;
  let sessionStats = { correct: 0, total: 0 };
  let showHint = false;
  let useAiCheck = Boolean(settings.has_gemini_key && settings.ai_provider === "gemini");
  let selectedTiles = [];
  let poolTiles = [];
  let isRecording = false;
  let recognizer = null;
  let spokenDraft = "";

  function resetCardState() {
    checkedResult = null;
    showHint = false;
    selectedTiles = [];
    spokenDraft = "";
    stopSpeaking();
    if (recognizer) {
      try { recognizer.abort(); } catch (_) {}
      recognizer = null;
      isRecording = false;
    }
    const item = items[idx];
    if (item) {
      poolTiles = shuffleWords(item.target_text);
      if (mode === "dictation" || mode === "speaking") {
        setTimeout(() => speakText(item.target_text, { lang: ttsLang, rate: ttsRate }), 220);
      }
    }
  }

  function renderDiffTokens(diff = []) {
    return diff
      .map((op) => {
        if (op.type === "equal") return `<span>${escapeHtml(op.text)}</span>`;
        if (op.type === "replace") {
          return `<span class="diff-wrong">${escapeHtml(op.user)}</span><span class="diff-expected">${escapeHtml(op.expected)}</span>`;
        }
        if (op.type === "extra") return `<span class="diff-wrong">${escapeHtml(op.user)}</span>`;
        if (op.type === "missing") return `<span class="diff-expected">+ ${escapeHtml(op.expected)}</span>`;
        return "";
      })
      .join(" ");
  }

  function draw() {
    if (idx >= items.length) {
      const pct = sessionStats.total ? Math.round((sessionStats.correct / sessionStats.total) * 100) : 100;
      root.innerHTML = `
        <div class="practice-container">
          <div class="card practice-card" style="text-align:center;">
            <div style="font-size:46px; margin-bottom:8px;">🎉</div>
            <h1 class="page-title" style="margin-bottom:8px;">Тренировка завершена!</h1>
            <p class="page-subtitle">Точность: <strong>${pct}%</strong> (${sessionStats.correct} из ${sessionStats.total} верно)</p>
            <div style="display:flex; gap:10px; justify-content:center; margin-top:24px; flex-wrap:wrap;">
              <button class="btn primary lg" id="repeat-btn">Ещё серия</button>
              <button class="btn secondary lg" id="go-errors-btn">Журнал ошибок</button>
              <button class="btn ghost lg" id="go-home-btn">На главную</button>
            </div>
          </div>
        </div>`;
      root.querySelector("#repeat-btn").addEventListener("click", () => navigate("practice", { mode: queueMode, topicId }));
      root.querySelector("#go-errors-btn").addEventListener("click", () => navigate("errors"));
      root.querySelector("#go-home-btn").addEventListener("click", () => navigate("dashboard"));
      refresh();
      return;
    }

    const item = items[idx];
    const progressPct = Math.round(((idx) / items.length) * 100);
    const hasCloze = Boolean(item.cloze_sentence && item.cloze_answer);
    const effectiveMode = mode === "cloze" && !hasCloze ? "typing" : mode;

    root.innerHTML = `
      <div class="practice-container">
        <div class="practice-topbar">
          <button class="btn ghost sm" id="exit-practice">← Выход</button>
          <div class="practice-progress-wrap">
            <div class="progress-track"><div class="progress-fill" style="width:${progressPct}%;"></div></div>
            <span style="font-size:13px; font-weight:700; color:var(--text-secondary); font-variant-numeric:tabular-nums; white-space:nowrap;">${idx + 1} / ${items.length}</span>
          </div>
          <span class="pill blue">${escapeHtml(item.topic_title || item.error_category || "Практика")}</span>
        </div>

        <!-- Mode Switcher (Apple Segmented Control) -->
        <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:16px;">
          <div class="segmented" id="mode-tabs">
            <button class="seg-btn ${effectiveMode === "typing" ? "active" : ""}" data-m="typing">⌨️ Письмо</button>
            <button class="seg-btn ${effectiveMode === "builder" ? "active" : ""}" data-m="builder">🧩 Сборка</button>
            <button class="seg-btn ${effectiveMode === "dictation" ? "active" : ""}" data-m="dictation">🎧 Диктант</button>
            <button class="seg-btn ${effectiveMode === "cloze" ? "active" : ""}" data-m="cloze" ${hasCloze ? "" : "disabled title='Для этой фразы пропуск не задан'"}>✏️ Пропуск</button>
            <button class="seg-btn ${effectiveMode === "speaking" ? "active" : ""}" data-m="speaking">🎤 Голос / Shadowing</button>
          </div>
          <button class="chip-btn" id="rate-toggle" title="Скорость озвучки">🔊 ${ttsRate}x</button>
        </div>

        <div class="card practice-card">
          ${
            effectiveMode === "dictation"
              ? `
                <div class="prompt-label">Прослушайте и запишите фразу</div>
                <div style="display:flex; align-items:center; gap:12px; margin-bottom:18px; flex-wrap:wrap;">
                  <button class="btn primary" id="play-dictation">${ICONS.volume} Прослушать (${ttsRate}x)</button>
                  <button class="btn secondary sm" id="play-slow">🐢 Медленно (0.75x)</button>
                  <span style="font-size:13px; color:var(--text-secondary);">Ctrl+Space — повтор аудио</span>
                </div>`
              : effectiveMode === "cloze"
              ? `
                <div class="prompt-label">Вставьте пропущенное слово</div>
                <p class="prompt-sentence">${escapeHtml(item.cloze_sentence)}</p>
                <p style="margin:-10px 0 16px; color:var(--text-secondary); font-size:14.5px;">Перевод: ${escapeHtml(item.prompt_ru)}</p>`
              : `
                <div class="prompt-label">${effectiveMode === "speaking" ? "Произнесите перевод вслух (или повторите за диктором)" : `Переведите на ${lang === "de" ? "немецкий" : "английский"}`}</div>
                <p class="prompt-sentence">${escapeHtml(item.prompt_ru)}</p>`
          }

          ${
            effectiveMode === "builder"
              ? `
                <div class="word-bank-zone" id="selected-zone">
                  ${
                    selectedTiles.length
                      ? selectedTiles.map((t, i) => `<button class="word-tile" data-remove-idx="${i}">${escapeHtml(t.w)}</button>`).join("")
                      : `<span style="color:var(--text-tertiary); align-self:center; font-size:14px;">Нажимайте на слова ниже, чтобы собрать фразу...</span>`
                  }
                </div>
                <div class="word-pool" id="pool-zone">
                  ${poolTiles
                    .map((t) => {
                      const isUsed = selectedTiles.some((s) => s.id === t.id);
                      return `<button class="word-tile ${isUsed ? "used" : ""}" data-pick-id="${t.id}">${escapeHtml(t.w)}</button>`;
                    })
                    .join("")}
                </div>`
              : effectiveMode === "speaking"
              ? `
                <div style="display:flex; flex-direction:column; align-items:center; gap:14px; padding:12px 0;">
                  <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; justify-content:center;">
                    <button class="btn secondary sm" id="shadow-listen-btn">${ICONS.volume} Послушать эталон (Shadowing)</button>
                  </div>
                  <button class="mic-hero-btn ${isRecording ? "recording" : ""}" id="mic-btn" title="Нажмите, чтобы говорить">
                    ${ICONS.mic}
                  </button>
                  <div style="font-size:13.5px; color:var(--text-secondary);">
                    ${
                      !isSpeechRecognitionSupported()
                        ? "Ваш браузер не поддерживает Web Speech STT — используйте Chrome/Safari или введите текст ниже."
                        : isRecording
                        ? "Слушаю... говорите чётко, нажмите ещё раз чтобы остановить"
                        : "Нажмите на микрофон и произнесите фразу"
                    }
                  </div>
                  <textarea class="answer-textarea" id="answer-input" placeholder="Здесь появится распознанная речь (можно подправить вручную)...">${escapeHtml(spokenDraft)}</textarea>
                </div>`
              : `
                <textarea class="answer-textarea" id="answer-input" placeholder="${effectiveMode === "cloze" ? "Введите пропущенное слово..." : "Напишите перевод здесь..."}" ${checkedResult ? "readonly" : ""}>${escapeHtml(spokenDraft)}</textarea>
                ${
                  lang === "de"
                    ? `<div class="umlaut-bar">
                        ${["ä", "ö", "ü", "ß", "Ä", "Ö", "Ü"].map((ch) => `<button type="button" class="umlaut-key" data-umlaut="${ch}">${ch}</button>`).join("")}
                      </div>`
                    : ""
                }`
          }

          ${showHint && item.hint ? `<div style="margin-top:10px; font-size:13.5px; color:var(--accent);">💡 Подсказка: ${escapeHtml(item.hint)}</div>` : ""}

          ${
            !checkedResult
              ? `
                <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; margin-top:18px; flex-wrap:wrap;">
                  <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                    <button class="btn ghost sm" id="hint-btn">💡 Подсказка</button>
                    <button class="btn ghost sm" id="skip-btn">Показать ответ</button>
                    ${
                      settings.has_gemini_key && settings.ai_provider === "gemini"
                        ? `<label style="display:inline-flex; align-items:center; gap:6px; font-size:12.5px; color:var(--text-secondary); cursor:pointer;">
                            <input type="checkbox" id="ai-check-toggle" ${useAiCheck ? "checked" : ""} /> AI-проверка синонимов
                          </label>`
                        : ""
                    }
                  </div>
                  <button class="btn primary lg" id="check-btn">Проверить ${ICONS.check}</button>
                </div>`
              : `
                <div class="diff-box ${checkedResult.status}">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                    <strong style="font-size:15.5px;">
                      ${checkedResult.status === "correct" ? "✅ " : checkedResult.status === "typo" ? "🟠 " : "❌ "}
                      ${escapeHtml(checkedResult.feedback_short)}
                    </strong>
                    <span class="pill ${checkedResult.is_correct ? "green" : "red"}">${Math.round(checkedResult.score)}%</span>
                  </div>

                  <div class="diff-tokens">${renderDiffTokens(checkedResult.diff)}</div>

                  <div class="explain-card">
                    ${
                      checkedResult.explanation_ru || item.explanation_ru
                        ? `<div><strong>Разбор:</strong> ${escapeHtml(checkedResult.explanation_ru || item.explanation_ru)}</div>`
                        : ""
                    }
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                      <div>
                        <span style="font-size:12px; color:var(--text-secondary); display:block;">Как говорят носители:</span>
                        <strong>${escapeHtml(item.native_variant || item.target_text)}</strong>
                      </div>
                      <div style="display:flex; gap:6px;">
                        <button class="btn secondary sm" id="speak-native">${ICONS.volume} 1x</button>
                        <button class="btn secondary sm" id="speak-native-slow">0.75x</button>
                      </div>
                    </div>
                    ${
                      checkedResult.logged_error
                        ? `<div style="font-size:12.5px; color:var(--red);">🔖 Автоматически сохранено в «Журнал ошибок» (${escapeHtml(checkedResult.logged_error.category)})</div>`
                        : checkedResult.rehab_result
                        ? `<div style="font-size:12.5px; color:var(--green);">🎯 Реабилитация ошибки: ${checkedResult.rehab_result.rehab_streak}/3 ${checkedResult.rehab_result.status === "resolved" ? "— Закрыто!" : ""}</div>`
                        : ""
                    }
                  </div>

                  <div style="display:flex; justify-content:flex-end; gap:10px; margin-top:14px;">
                    <button class="btn primary lg" id="next-btn">Следующая фраза ${ICONS.arrowRight}</button>
                  </div>
                </div>`
          }
        </div>
      </div>
    `;

    // Bind events
    root.querySelector("#exit-practice")?.addEventListener("click", () => {
      stopSpeaking();
      navigate(topicId ? "courses" : "dashboard");
    });

    root.querySelectorAll("#mode-tabs .seg-btn").forEach((b) => {
      b.addEventListener("click", () => {
        if (b.disabled) return;
        mode = b.getAttribute("data-m");
        resetCardState();
        draw();
      });
    });

    root.querySelector("#rate-toggle")?.addEventListener("click", () => {
      ttsRate = ttsRate === 1.0 ? 0.75 : ttsRate === 0.75 ? 1.25 : 1.0;
      draw();
    });

    root.querySelector("#play-dictation")?.addEventListener("click", () => speakText(item.target_text, { lang: ttsLang, rate: ttsRate }));
    root.querySelector("#play-slow")?.addEventListener("click", () => speakText(item.target_text, { lang: ttsLang, rate: 0.75 }));
    root.querySelector("#shadow-listen-btn")?.addEventListener("click", () => speakText(item.target_text, { lang: ttsLang, rate: ttsRate }));

    const textarea = root.querySelector("#answer-input");
    if (textarea && !checkedResult) {
      textarea.focus();
      textarea.addEventListener("input", () => {
        spokenDraft = textarea.value;
      });
      textarea.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
          e.preventDefault();
          submitAnswer();
        }
      });
    }

    root.querySelectorAll("[data-umlaut]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (!textarea || checkedResult) return;
        const ch = btn.getAttribute("data-umlaut");
        const start = textarea.selectionStart;
        const end = textarea.selectionEnd;
        textarea.value = textarea.value.slice(0, start) + ch + textarea.value.slice(end);
        spokenDraft = textarea.value;
        textarea.focus();
        textarea.setSelectionRange(start + ch.length, start + ch.length);
      });
    });

    root.querySelectorAll("[data-pick-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (checkedResult) return;
        const pid = Number(btn.getAttribute("data-pick-id"));
        const tile = poolTiles.find((t) => t.id === pid);
        if (tile) {
          selectedTiles.push(tile);
          draw();
        }
      });
    });

    root.querySelectorAll("[data-remove-idx]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (checkedResult) return;
        const ri = Number(btn.getAttribute("data-remove-idx"));
        selectedTiles.splice(ri, 1);
        draw();
      });
    });

    root.querySelector("#mic-btn")?.addEventListener("click", () => {
      if (!isSpeechRecognitionSupported()) {
        toast("Web Speech STT недоступен в этом браузере. Попробуйте Chrome или Safari.");
        return;
      }
      if (isRecording && recognizer) {
        recognizer.stop();
        isRecording = false;
        draw();
        return;
      }
      stopSpeaking();
      isRecording = true;
      draw();
      recognizer = createSpeechRecognizer({
        lang: ttsLang,
        onInterim: (txt) => {
          spokenDraft = txt;
          const ta = root.querySelector("#answer-input");
          if (ta) ta.value = txt;
        },
        onFinal: (txt) => {
          spokenDraft = txt;
        },
        onError: (err) => {
          toast(`Микрофон: ${err}`);
          isRecording = false;
          draw();
        },
        onEnd: () => {
          isRecording = false;
          draw();
        },
      });
      if (recognizer) recognizer.start();
    });

    root.querySelector("#hint-btn")?.addEventListener("click", () => {
      showHint = !showHint;
      draw();
    });
    root.querySelector("#ai-check-toggle")?.addEventListener("change", (e) => {
      useAiCheck = e.target.checked;
    });

    root.querySelector("#skip-btn")?.addEventListener("click", () => submitAnswer(true));
    root.querySelector("#check-btn")?.addEventListener("click", () => submitAnswer(false));

    root.querySelector("#speak-native")?.addEventListener("click", () =>
      speakText(item.native_variant || item.target_text, { lang: ttsLang, rate: 1.0 })
    );
    root.querySelector("#speak-native-slow")?.addEventListener("click", () =>
      speakText(item.native_variant || item.target_text, { lang: ttsLang, rate: 0.75 })
    );
    root.querySelector("#next-btn")?.addEventListener("click", () => {
      idx++;
      resetCardState();
      draw();
    });

    // Hotkeys when answer already checked
    if (checkedResult) {
      root.querySelector("#next-btn")?.focus();
    }
  }

  async function submitAnswer(revealOnly = false) {
    const item = items[idx];
    const hasCloze = Boolean(item.cloze_sentence && item.cloze_answer);
    const effectiveMode = mode === "cloze" && !hasCloze ? "typing" : mode;

    let userAnswer = "";
    if (!revealOnly) {
      if (effectiveMode === "builder") {
        userAnswer = selectedTiles.map((t) => t.w).join(" ").replace(/\s+([.,?!;:])/g, "$1");
      } else {
        userAnswer = (root.querySelector("#answer-input")?.value || spokenDraft || "").trim();
      }
    }

    const target = effectiveMode === "cloze" ? item.cloze_answer : item.target_text;
    const alts = effectiveMode === "cloze" ? [] : (item.alternatives || []);

    const res = await api.checkAnswer({
      user_answer: userAnswer,
      target_text: target,
      alternatives: alts,
      language_code: lang,
      mode: effectiveMode,
      exercise_id: item.id,
      error_id: item.error_id || null,
      prompt_ru: item.prompt_ru,
      error_category: item.error_category,
      explanation_ru: item.explanation_ru,
      use_ai_check: useAiCheck && effectiveMode === "typing",
    });

    checkedResult = res;
    sessionStats.total += 1;
    if (res.is_correct) sessionStats.correct += 1;
    if (settings.auto_play_audio !== "false") {
      speakText(item.native_variant || item.target_text, { lang: ttsLang, rate: ttsRate });
    }
    draw();
  }

  // Ctrl+Space hotkey for audio replay
  const onKey = (e) => {
    if (e.ctrlKey && e.code === "Space" && items[idx]) {
      e.preventDefault();
      speakText(items[idx].target_text, { lang: ttsLang, rate: ttsRate });
    }
  };
  window.addEventListener("keydown", onKey);
  ctx.onCleanup(() => {
    window.removeEventListener("keydown", onKey);
    stopSpeaking();
    if (recognizer) try { recognizer.abort(); } catch (_) {}
  });

  resetCardState();
  draw();
}
