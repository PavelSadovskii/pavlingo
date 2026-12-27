import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { createSpeechRecognizer, isSpeechRecognitionSupported, speakText, stopSpeaking } from "../speech.js";
import { buildScriptableSyncUrl, syncWidgetToGist, updateAppBadge } from "../widget_sync.js";
import { attachWordBuilderDnD } from "../word_builder_dnd.js";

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

const TRIVIAL_SKIP = new Set(["i", "a", "it", "is", "to", "in", "of", "the", "and", "but", "or", "we", "he", "she", "you", "my", "our", "this", "that"]);

/**
 * Dynamic Smart Cloze Generator:
 * - Works on EVERY exercise (even without a preset cloze_sentence)
 * - Shifts the blank to a DIFFERENT key word when retrying mistakes or clicking "Другой пропуск"!
 */
function buildDynamicCloze(item, avoidWords = new Set(), forceNewBlank = false) {
  if (!forceNewBlank && item.cloze_sentence && item.cloze_answer && !avoidWords.has(item.cloze_answer.toLowerCase())) {
    return { sentence: item.cloze_sentence, answer: item.cloze_answer };
  }

  const text = item.target_text || "";
  const matches = [];
  const regex = /[A-Za-zÄÖÜäöüß'-]{2,}/g;
  let m;
  while ((m = regex.exec(text)) !== null) {
    matches.push({ word: m[0], index: m.index, end: m.index + m[0].length });
  }
  if (!matches.length) {
    return { sentence: item.cloze_sentence || "___", answer: item.cloze_answer || text };
  }

  // Prefer meaningful content/grammar words (length >= 4 or grammar keywords) not yet blanked
  const freshMeaningful = matches.filter(
    (x) => !avoidWords.has(x.word.toLowerCase()) && (x.word.length >= 4 || !TRIVIAL_SKIP.has(x.word.toLowerCase()))
  );
  const freshAny = matches.filter((x) => !avoidWords.has(x.word.toLowerCase()));
  const pool = freshMeaningful.length ? freshMeaningful : (freshAny.length ? freshAny : matches);

  // Pick a random candidate from the best pool
  const picked = pool[Math.floor(Math.random() * pool.length)];
  const sentence = text.slice(0, picked.index) + "___" + text.slice(picked.end);
  return { sentence, answer: picked.word };
}

function renderClickableWords(sentence) {
  return sentence.replace(/([A-Za-zÄÖÜäöüß'-]{2,})/g, (w) => {
    const safe = escapeHtml(w);
    return `<span class="clickable-word" data-quick-word="${safe}" title="Нажмите, чтобы добавить «${safe}» в словарь">${safe}</span>`;
  });
}

function buildSmartHint(item, mode, currentCloze) {
  const parts = [];
  if (mode === "dictation") {
    if (item.prompt_ru) parts.push(`Перевод: ${item.prompt_ru}`);
    if (item.hint) parts.push(`Ключевые слова: ${item.hint}`);
  } else if (mode === "cloze") {
    const ans = (currentCloze?.answer || "").trim();
    if (ans) parts.push(`Слово на «${ans[0]}…», длина: ${ans.length} букв`);
    if (item.hint) parts.push(item.hint);
  } else if (mode === "builder") {
    const words = (item.target_text || "").trim().split(/\s+/).filter(Boolean);
    if (words.length >= 2) parts.push(`Начинается с: «${words[0]} ${words[1]} …»`);
    if (item.hint) parts.push(item.hint);
  } else {
    if (item.hint) parts.push(item.hint);
    else if (item.target_text) {
      const words = item.target_text.trim().split(/\s+/).filter(Boolean);
      parts.push(`Начало: «${words.slice(0, 2).join(" ")} …»`);
    }
  }
  return parts.join(" • ") || "Вспомните базовую конструкцию из теории главы.";
}

export async function renderPractice(root, ctx) {
  const { data, params = {}, navigate, toast, refresh, openWordModal } = ctx;
  const lang = data.language;
  const settings = data.settings;
  const hasGemini = Boolean(settings.has_gemini_key && settings.ai_provider === "gemini");
  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  const ttsVoice = lang === "de" ? (settings.tts_voice_de || "") : (settings.tts_voice_en || "");
  let ttsRate = Number(settings.tts_rate || 1.0);
  const say = (txt, rateOverride = ttsRate) => speakText(txt, { lang: ttsLang, rate: rateOverride, voiceName: ttsVoice });

  let mode = params.practiceMode || "typing"; // typing | builder | dictation | cloze | speaking
  let queueMode = params.mode || (params.topicId ? "topic" : "mixed");
  let topicId = params.topicId || "";

  const queueLimit = Number(params.limit || (topicId ? 10 : 10));
  root.innerHTML = `<div class="loading-state"><div class="spinner"></div><p>Подбираем уникальные задания для тренировки...</p></div>`;
  const qRes = await api.getPracticeQueue({ lang, topicId, mode: queueMode, practiceMode: mode, limit: queueLimit });
  let items = qRes.items || [];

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
  let alreadyDone = Number(qRes.already_done || 0);
  let bucketTotal = Number(qRes.bucket_total || items.length);
  let roundNumber = 1;
  let isRetryRound = false;
  let checkedResult = null;
  let sessionStats = { correct: 0, total: 0 };
  let sessionMistakes = [];
  const seenIds = new Set(items.map((x) => x.id));
  const usedClozeByItem = new Map(); // item.id -> Set of previously blanked words
  let currentCloze = { sentence: "", answer: "" };
  let loadingBonus = false;

  let showHint = false;
  let useAiCheck = hasGemini;
  let selectedTiles = [];
  let poolTiles = [];
  let isRecording = false;
  let recognizer = null;
  let spokenDraft = "";

  function resetCardState(forceNewBlank = false) {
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
      const avoid = usedClozeByItem.get(item.id) || new Set();
      currentCloze = buildDynamicCloze(item, avoid, forceNewBlank || isRetryRound);
      if (mode === "dictation" || mode === "speaking") {
        setTimeout(() => say(item.target_text), 220);
      }
    }
  }

  function renderDiffTokens(diff = []) {
    return diff
      .map((op) => {
        if (op.type === "equal") return renderClickableWords(op.text);
        if (op.type === "replace") {
          return `<span class="diff-wrong">${escapeHtml(op.user)}</span><span class="diff-expected">${renderClickableWords(op.expected)}</span>`;
        }
        if (op.type === "extra") return `<span class="diff-wrong">${escapeHtml(op.user)}</span>`;
        if (op.type === "missing") return `<span class="diff-expected">+ ${renderClickableWords(op.expected)}</span>`;
        return "";
      })
      .join(" ");
  }

  function draw() {
    if (idx >= items.length) {
      const pct = sessionStats.total ? Math.round((sessionStats.correct / sessionStats.total) * 100) : 100;
      const hasMistakes = sessionMistakes.length > 0;
      const activeTopicTitle = items[0]?.topic_title || "Тренировка";

      const chapterFlow = [
        { mode: "cloze", label: "Упражнение A · Пропуски" },
        { mode: "builder", label: "Упражнение B · Сборка фраз" },
        { mode: "typing", label: "Упражнение C · Перевод RU→EN" },
        { mode: "dictation", label: "Упражнение D · Диктант" },
        { mode: "speaking", label: "Упражнение E · Голос" },
      ];
      const curFlowIdx = chapterFlow.findIndex((f) => f.mode === mode);
      const nextFlow =
        topicId && curFlowIdx >= 0 && curFlowIdx < chapterFlow.length - 1
          ? chapterFlow[curFlowIdx + 1]
          : !topicId
          ? chapterFlow[(curFlowIdx + 1) % chapterFlow.length]
          : null;
      const nextStepIsWriting = Boolean(topicId && !nextFlow);
      const nextExerciseLabel = nextFlow
        ? `→ Следующее упражнение (${nextFlow.label})`
        : nextStepIsWriting
        ? "✍️ Следующий шаг: Письмо главы →"
        : "";

      root.innerHTML = `
        <div class="practice-container">
          <div class="card practice-card" style="text-align:center;">
            <div style="font-size:48px; margin-bottom:8px;">${hasMistakes ? "🎯" : "🎉"}</div>
            <div style="display:flex; justify-content:center; gap:8px; margin-bottom:10px; flex-wrap:wrap;">
              <span class="pill blue">Серия #${roundNumber}</span>
              <span class="pill ${pct === 100 ? "green" : "orange"}">Точность: ${pct}%</span>
              <span class="pill indigo">${sessionStats.correct} / ${sessionStats.total} верно</span>
            </div>
            <h1 class="page-title" style="margin-bottom:8px;">
              ${hasMistakes ? "Серия завершена — закрепим ошибки!" : "Идеально! Серия пройдена без ошибок"}
            </h1>
            <p class="page-subtitle" style="max-width:540px; margin:0 auto 22px;">
              ${
                hasMistakes
                  ? `В этой серии было ошибок: <strong>${sessionMistakes.length}</strong>. Можно сразу повторить именно эти предложения — в режиме «Пропуск» система <strong>поменяет пропущенные слова местами</strong>, чтобы закрепить всю конструкцию!`
                  : `Отличный результат по теме «${escapeHtml(activeTopicTitle)}»! Можно сразу перейти к следующему упражнению или добавить ещё +5 заданий.`
              }
            </p>

            <div id="pr-daily-status" class="dq-goal-summary" style="margin-bottom:16px;">
              <div style="font-size:13px; color:var(--text-secondary);">Обновляем прогресс за сегодня и виджет...</div>
            </div>

            <div style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap;">
              ${
                hasMistakes
                  ? `<button class="btn primary lg" id="retry-mistakes-btn">🔁 Отработать ошибки (${sessionMistakes.length} • новые пропуски)</button>`
                  : ""
              }
              ${
                nextExerciseLabel
                  ? `<button class="btn ${hasMistakes ? "secondary" : "primary"} lg" id="next-exercise-btn" style="white-space:normal; line-height:1.3;">${escapeHtml(nextExerciseLabel)}</button>`
                  : ""
              }
              <button class="btn ${!hasMistakes && !nextExerciseLabel ? "primary" : "secondary"} lg" id="bonus-5-btn" ${loadingBonus ? "disabled" : ""}>
                ${loadingBonus ? "⏳ Генерируем +5 новых заданий..." : `⚡ Ещё +5 новых заданий ${hasGemini ? "(Gemini AI)" : ""}`}
              </button>
              ${topicId ? `<button class="btn secondary lg" id="go-textbook-btn">📖 Все упражнения главы</button>` : ""}
              <a class="btn secondary lg" id="pr-widget-sync" href="#" style="text-decoration:none;" hidden>📲 Обновить виджет iPhone</a>
              <button class="btn ghost lg" id="go-errors-btn">Журнал ошибок</button>
              <button class="btn ghost lg" id="go-home-btn">На главную</button>
            </div>
          </div>
        </div>`;

      // Silent refresh + auto-sync iPhone Widget (Gist + 1-tap Scriptable URL)
      refresh({ silent: true });
      (async () => {
        try {
          const [freshBoot, wPayload, gistRes] = await Promise.all([
            api.bootstrap(lang),
            api.getWidgetPayload(lang),
            syncWidgetToGist(lang, { force: true }).catch(() => ({ ok: false })),
          ]);
          const fg = freshBoot.goal_progress;
          if (fg) updateAppBadge(fg);
          const statusEl = root.querySelector("#pr-daily-status");
          if (statusEl && fg) {
            const minC = fg.daily_min_credit || 15;
            const credited = Boolean(fg.day_credited || fg.daily_completed);
            statusEl.innerHTML = `
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:6px;">
                <strong style="font-size:13.5px; color:${credited ? "var(--green)" : "var(--text-primary)"};">
                  ${credited ? `✅ День засчитан! Выполнено ${fg.daily_done} заданий` : `⚡ Прогресс дня: ${fg.daily_done} / ${minC} до зачёта дня`}
                </strong>
                <span class="pill ${credited ? "green" : "blue"}">🔥 Страйк: ${freshBoot.streak} дн.</span>
              </div>
              <div class="progress-track" style="height:7px;">
                <div class="progress-fill ${credited ? "green" : ""}" style="width:${Math.min(100, Math.round((fg.daily_done / Math.max(1, minC)) * 100))}%;"></div>
              </div>
              <div style="font-size:12px; color:var(--text-secondary); margin-top:6px;">
                ${credited ? `Полная цель дня: ${fg.daily_done}/${fg.daily_target} • ` : ""}⏳ До цели учебника: ${fg.hours_left} ч • ${fg.units_left ?? fg.topics_left} юнитов • ${fg.words_left} слов
              </div>`;
          }
          const syncLink = root.querySelector("#pr-widget-sync");
          if (syncLink && wPayload) {
            syncLink.href = buildScriptableSyncUrl(wPayload);
            syncLink.textContent = gistRes?.ok ? "📲 Виджет синхронизирован ✓" : "📲 Обновить виджет iPhone";
            syncLink.hidden = false;
          }
        } catch (_) {}
      })();

      root.querySelector("#next-exercise-btn")?.addEventListener("click", () => {
        if (nextFlow) {
          navigate("practice", { mode: queueMode, topicId, practiceMode: nextFlow.mode, limit: queueLimit });
        } else if (nextStepIsWriting && topicId) {
          navigate("courses", { topicId, step: "writing" });
        }
      });

      root.querySelector("#go-textbook-btn")?.addEventListener("click", () => {
        navigate("courses", { topicId, step: "practice" });
      });

      root.querySelector("#retry-mistakes-btn")?.addEventListener("click", () => {
        items = [...sessionMistakes];
        alreadyDone = 0;
        bucketTotal = items.length;
        sessionMistakes = [];
        sessionStats = { correct: 0, total: 0 };
        idx = 0;
        roundNumber++;
        isRetryRound = true;
        resetCardState(true);
        draw();
      });

      root.querySelector("#bonus-5-btn")?.addEventListener("click", async () => {
        loadingBonus = true;
        draw();
        try {
          const bonus = await api.generateMoreExercises({
            language_code: lang,
            topic_id: topicId,
            topic_title: activeTopicTitle,
            count: 5,
            exclude_ids: Array.from(seenIds),
          });
          if (bonus.items?.length) {
            items = bonus.items;
            alreadyDone = 0;
            bucketTotal = items.length;
            bonus.items.forEach((x) => seenIds.add(x.id));
            sessionMistakes = [];
            sessionStats = { correct: 0, total: 0 };
            idx = 0;
            roundNumber++;
            isRetryRound = false;
            toast(bonus.source === "ai" ? `✦ Gemini создал ${bonus.items.length} новых заданий!` : `Подобрано ${bonus.items.length} свежих заданий!`);
            resetCardState(false);
          } else {
            toast("Новых заданий пока нет — попробуйте другую тему");
          }
        } catch (err) {
          toast(`Ошибка: ${err.message}`);
        } finally {
          loadingBonus = false;
          draw();
        }
      });

      root.querySelector("#go-errors-btn")?.addEventListener("click", () => navigate("errors"));
      root.querySelector("#go-home-btn")?.addEventListener("click", () => navigate("dashboard"));
      return;
    }

    const item = items[idx];
    const displayTotal = isRetryRound ? items.length : Math.max(alreadyDone + items.length, bucketTotal);
    const displayCurrent = isRetryRound ? idx + 1 : Math.min(displayTotal, alreadyDone + idx + 1);
    const progressPct = Math.round(((isRetryRound ? idx : alreadyDone + idx) / Math.max(1, displayTotal)) * 100);
    const nativeSentence = item.native_variant || item.target_text;

    root.innerHTML = `
      <div class="practice-container">
        <div class="practice-topbar">
          <button class="btn ghost sm" id="exit-practice">← Выход</button>
          <div class="practice-progress-wrap">
            <div class="progress-track"><div class="progress-fill" style="width:${progressPct}%;"></div></div>
            <span style="font-size:13px; font-weight:700; color:var(--text-secondary); font-variant-numeric:tabular-nums; white-space:nowrap;">${displayCurrent} / ${displayTotal}</span>
          </div>
          <span class="pill ${isRetryRound ? "orange" : "blue"}">
            ${isRetryRound ? "🔁 Повтор ошибок" : escapeHtml(item.topic_title || item.error_category || "Практика")}
          </span>
        </div>

        <!-- Mode Switcher (Apple Segmented Control) -->
        <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:16px;">
          <div class="segmented" id="mode-tabs">
            <button class="seg-btn ${mode === "typing" ? "active" : ""}" data-m="typing">⌨️ Письмо</button>
            <button class="seg-btn ${mode === "builder" ? "active" : ""}" data-m="builder">🧩 Сборка</button>
            <button class="seg-btn ${mode === "dictation" ? "active" : ""}" data-m="dictation">🎧 Диктант</button>
            <button class="seg-btn ${mode === "cloze" ? "active" : ""}" data-m="cloze">✏️ Пропуск</button>
            <button class="seg-btn ${mode === "speaking" ? "active" : ""}" data-m="speaking">🎤 Голос</button>
          </div>
          <div style="display:flex; gap:6px; align-items:center;">
            ${mode === "cloze" && !checkedResult ? `<button class="chip-btn" id="shuffle-blank-btn" title="Заменить пропущенное слово на другое в этой же фразе">🔀 Другой пропуск</button>` : ""}
            <button class="chip-btn" id="rate-toggle" title="Скорость озвучки">🔊 ${ttsRate}x</button>
          </div>
        </div>

        <div class="card practice-card">
          ${
            mode === "dictation"
              ? `
                <div class="prompt-label">Прослушайте и запишите фразу</div>
                <div style="display:flex; align-items:center; gap:12px; margin-bottom:18px; flex-wrap:wrap;">
                  <button class="btn primary" id="play-dictation">${ICONS.volume} Прослушать (${ttsRate}x)</button>
                  <button class="btn secondary sm" id="play-slow">🐢 Медленно (0.75x)</button>
                  <span style="font-size:13px; color:var(--text-secondary);">Ctrl+Space — повтор аудио</span>
                </div>`
              : mode === "cloze"
              ? `
                <div class="prompt-label">Вставьте пропущенное слово ${isRetryRound ? "(новый пропуск!)" : ""}</div>
                <p class="prompt-sentence">${escapeHtml(currentCloze.sentence)}</p>
                <p style="margin:-10px 0 16px; color:var(--text-secondary); font-size:14.5px;">Перевод: ${escapeHtml(item.prompt_ru)}</p>`
              : `
                <div class="prompt-label">${mode === "speaking" ? "Произнесите перевод вслух (или повторите за диктором)" : `Переведите на ${lang === "de" ? "немецкий" : "английский"}`}</div>
                <p class="prompt-sentence">${escapeHtml(item.prompt_ru)}</p>`
          }

          ${
            mode === "builder"
              ? `
                <div class="word-bank-zone" id="selected-zone">
                  ${
                    selectedTiles.length
                      ? selectedTiles.map((t, i) => `<button type="button" class="word-tile" data-sel-idx="${i}" ${checkedResult ? "disabled" : ""}>${escapeHtml(t.w)}</button>`).join("")
                      : `<span style="color:var(--text-tertiary); align-self:center; font-size:14px;">Нажимайте или перетаскивайте слова сюда...</span>`
                  }
                </div>
                <div class="word-pool" id="pool-zone">
                  ${poolTiles
                    .map((t) => {
                      const isUsed = selectedTiles.some((s) => s.id === t.id);
                      return `<button type="button" class="word-tile ${isUsed ? "used" : ""}" data-pool-id="${t.id}" ${checkedResult ? "disabled" : ""}>${escapeHtml(t.w)}</button>`;
                    })
                    .join("")}
                </div>
                ${!checkedResult ? `<div class="builder-dnd-hint">💡 Тап — добавить/убрать • Зажмите и перетащите слово в любое место предложения</div>` : ""}`
              : mode === "speaking"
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
                <textarea class="answer-textarea" id="answer-input" placeholder="${mode === "cloze" ? "Введите пропущенное слово..." : "Напишите перевод здесь..."}" ${checkedResult ? "readonly" : ""}>${escapeHtml(spokenDraft)}</textarea>
                ${
                  lang === "de"
                    ? `<div class="umlaut-bar">
                        ${["ä", "ö", "ü", "ß", "Ä", "Ö", "Ü"].map((ch) => `<button type="button" class="umlaut-key" data-umlaut="${ch}">${ch}</button>`).join("")}
                      </div>`
                    : ""
                }`
          }

          ${
            showHint && !checkedResult
              ? `<div style="margin-top:12px; padding:10px 13px; border-radius:12px; background:var(--orange-soft); border:1px solid rgba(255,149,0,0.32); color:var(--text-primary); font-size:13.5px; line-height:1.45;">
                  💡 <strong>Подсказка:</strong> ${escapeHtml(buildSmartHint(item, mode, currentCloze))}
                </div>`
              : ""
          }

          ${
            !checkedResult
              ? `
                <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; margin-top:18px; flex-wrap:wrap;">
                  <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                    <button class="btn ghost sm" id="hint-btn">💡 Подсказка</button>
                    <button class="btn ghost sm" id="skip-btn">Показать ответ</button>
                    ${
                      hasGemini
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
                    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                      <strong style="font-size:15.5px;">
                        ${checkedResult.status === "correct" ? "✅ " : checkedResult.status === "typo" ? "🟠 " : "❌ "}
                        ${escapeHtml(checkedResult.feedback_short)}
                      </strong>
                      <span class="pill ${checkedResult.is_correct ? "green" : "red"}">${Math.round(checkedResult.score)}%</span>
                    </div>
                    <button class="btn primary" id="next-btn" style="flex-shrink:0;">Далее ${ICONS.arrowRight}</button>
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
                        <span style="font-size:12px; color:var(--text-secondary); display:block;">Как говорят носители (клик по слову → добавить в словарь):</span>
                        <strong>${renderClickableWords(nativeSentence)}</strong>
                      </div>
                      <div style="display:flex; gap:6px; flex-wrap:wrap;">
                        <button class="btn secondary sm" id="speak-native">${ICONS.volume} 1x</button>
                        <button class="btn secondary sm" id="speak-native-slow">0.75x</button>
                        <button class="chip-btn" id="save-phrase-srs-btn">+ Конструкцию в словарь (SRS)</button>
                      </div>
                    </div>
                    ${
                      checkedResult.logged_error
                        ? `<div style="font-size:12.5px; color:var(--red);">🔖 Сохранено в «Журнал ошибок» (${escapeHtml(checkedResult.logged_error.category)}) — вернётся на повтор в конце серии!</div>`
                        : checkedResult.rehab_result
                        ? `<div style="font-size:12.5px; color:var(--green);">🎯 Реабилитация ошибки: ${checkedResult.rehab_result.rehab_streak}/3 ${checkedResult.rehab_result.status === "resolved" ? "— Закрыто!" : ""}</div>`
                        : ""
                    }
                    ${
                      !checkedResult.is_correct && checkedResult.remediation
                        ? `<div style="margin-top:6px; padding:9px 11px; border-radius:11px; background:var(--orange-soft); border:1px solid rgba(255,149,0,0.3); display:flex; flex-direction:column; gap:7px;">
                            <div style="font-size:12.5px;">🎯 <strong>${escapeHtml(checkedResult.remediation.category)}:</strong> ${escapeHtml(checkedResult.remediation.tip)}</div>
                            <div style="display:flex; gap:6px; flex-wrap:wrap;">
                              ${
                                checkedResult.remediation.practice_mode === "vocab"
                                  ? `<button type="button" class="chip-btn" id="pr-rem-vocab-unit" style="color:var(--accent); font-weight:700;">🃏 Слова главы (Quizlet)</button>
                                     <button type="button" class="chip-btn" id="pr-rem-oxford">📚 Колоды Oxford (B1–C1)</button>`
                                  : `<button type="button" class="chip-btn" id="pr-rem-theory">📖 Теория (${escapeHtml(checkedResult.remediation.unit_label)})</button>
                                     <button type="button" class="chip-btn" id="pr-rem-drill" style="color:var(--accent); font-weight:700;">⚡ Закрепить эту тему</button>`
                              }
                            </div>
                          </div>`
                        : ""
                    }
                  </div>
                </div>`
          }
        </div>
      </div>
    `;

    // Bind events
    root.querySelector("#exit-practice")?.addEventListener("click", () => {
      stopSpeaking();
      refresh({ silent: true }).catch(() => {});
      if (topicId) navigate("courses", { topicId, step: "practice" });
      else navigate("dashboard");
    });

    root.querySelectorAll("#mode-tabs .seg-btn").forEach((b) => {
      b.addEventListener("click", async () => {
        const nextMode = b.getAttribute("data-m");
        if (!nextMode || nextMode === mode) return;
        mode = nextMode;
        if (queueMode !== "weak_spots") {
          const freshRes = await api.getPracticeQueue({
            lang,
            topicId,
            mode: queueMode,
            practiceMode: mode,
            limit: queueLimit,
            exclude: Array.from(seenIds),
          });
          if (freshRes.items?.length) {
            items = freshRes.items;
            alreadyDone = Number(freshRes.already_done || 0);
            bucketTotal = Number(freshRes.bucket_total || items.length);
            freshRes.items.forEach((x) => seenIds.add(x.id));
            idx = 0;
            isRetryRound = false;
            sessionMistakes = [];
            sessionStats = { correct: 0, total: 0 };
          }
        }
        resetCardState(false);
        draw();
      });
    });

    root.querySelector("#shuffle-blank-btn")?.addEventListener("click", () => {
      const set = usedClozeByItem.get(item.id) || new Set();
      if (currentCloze.answer) set.add(currentCloze.answer.toLowerCase());
      usedClozeByItem.set(item.id, set);
      currentCloze = buildDynamicCloze(item, set, true);
      spokenDraft = "";
      draw();
    });

    root.querySelector("#rate-toggle")?.addEventListener("click", () => {
      ttsRate = ttsRate === 1.0 ? 0.75 : ttsRate === 0.75 ? 1.25 : 1.0;
      draw();
    });

    root.querySelector("#play-dictation")?.addEventListener("click", () => say(item.target_text));
    root.querySelector("#play-slow")?.addEventListener("click", () => say(item.target_text, 0.75));
    root.querySelector("#shadow-listen-btn")?.addEventListener("click", () => say(item.target_text));

    const textarea = root.querySelector("#answer-input");
    if (textarea && !checkedResult) {
      textarea.focus();
      textarea.addEventListener("input", () => { spokenDraft = textarea.value; });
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

    if (mode === "builder") {
      attachWordBuilderDnD({
        root,
        zoneSelector: "#selected-zone",
        poolSelector: "#pool-zone",
        getSelected: () => selectedTiles,
        getPool: () => poolTiles,
        isLocked: () => Boolean(checkedResult),
        onChange: () => draw(),
      });
    }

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
        onFinal: (txt) => { spokenDraft = txt; },
        onError: (err) => { toast(`Микрофон: ${err}`); isRecording = false; draw(); },
        onEnd: () => { isRecording = false; draw(); },
      });
      if (recognizer) recognizer.start();
    });

    root.querySelector("#hint-btn")?.addEventListener("click", () => { showHint = !showHint; draw(); });
    root.querySelector("#ai-check-toggle")?.addEventListener("change", (e) => { useAiCheck = e.target.checked; });
    root.querySelector("#skip-btn")?.addEventListener("click", () => submitAnswer(true));
    root.querySelector("#check-btn")?.addEventListener("click", () => submitAnswer(false));

    root.querySelector("#pr-rem-theory")?.addEventListener("click", () => {
      const rem = checkedResult?.remediation;
      if (rem?.topic_id) navigate("courses", { topicId: rem.topic_id, step: "theory" });
    });
    root.querySelector("#pr-rem-drill")?.addEventListener("click", () => {
      const rem = checkedResult?.remediation;
      if (rem?.topic_id) navigate("practice", { mode: "topic", topicId: rem.topic_id, practiceMode: rem.practice_mode || "cloze" });
    });
    root.querySelector("#pr-rem-vocab-unit")?.addEventListener("click", () => {
      const rem = checkedResult?.remediation;
      if (rem?.topic_id) navigate("courses", { topicId: rem.topic_id, step: "vocab" });
      else navigate("vocabulary");
    });
    root.querySelector("#pr-rem-oxford")?.addEventListener("click", () => navigate("vocabulary"));

    root.querySelector("#speak-native")?.addEventListener("click", () => say(item.target_text, 1.0));
    root.querySelector("#speak-native-slow")?.addEventListener("click", () => say(item.target_text, 0.75));

    root.querySelector("#save-phrase-srs-btn")?.addEventListener("click", () => {
      openWordModal({
        term: mode === "cloze" ? currentCloze.answer : nativeSentence,
        translation_ru: item.prompt_ru,
        topic_tag: item.topic_title || "Конструкции",
        example_target: nativeSentence,
      });
    });

    root.querySelectorAll("[data-quick-word]").forEach((el) => {
      el.addEventListener("click", () => {
        openWordModal({
          term: el.getAttribute("data-quick-word"),
          translation_ru: "",
          topic_tag: item.topic_title || "Из тренажёра",
          example_target: nativeSentence,
        });
      });
    });

    root.querySelector("#next-btn")?.addEventListener("click", () => {
      idx++;
      resetCardState(false);
      draw();
    });

    if (checkedResult) {
      root.querySelector("#next-btn")?.focus();
    }
  }

  async function submitAnswer(revealOnly = false) {
    const item = items[idx];
    let userAnswer = "";
    if (!revealOnly) {
      if (mode === "builder") {
        userAnswer = selectedTiles.map((t) => t.w).join(" ").replace(/\s+([.,?!;:])/g, "$1");
      } else {
        userAnswer = (root.querySelector("#answer-input")?.value || spokenDraft || "").trim();
      }
    }

    const target = mode === "cloze" ? currentCloze.answer : item.target_text;
    const alts = mode === "cloze" ? [] : (item.alternatives || []);

    // Remember which cloze word was just tested so retries shift to a NEW blank!
    if (mode === "cloze" && currentCloze.answer) {
      const set = usedClozeByItem.get(item.id) || new Set();
      set.add(currentCloze.answer.toLowerCase());
      usedClozeByItem.set(item.id, set);
    }

    const res = await api.checkAnswer({
      user_answer: userAnswer,
      target_text: target,
      full_target_text: item.target_text,
      alternatives: alts,
      language_code: lang,
      mode,
      exercise_id: item.id,
      error_id: item.error_id || null,
      prompt_ru: item.prompt_ru,
      error_category: item.error_category,
      explanation_ru: item.explanation_ru,
      use_ai_check: useAiCheck && mode === "typing",
    });

    checkedResult = res;
    sessionStats.total += 1;
    if (res.is_correct) {
      sessionStats.correct += 1;
    } else if (!sessionMistakes.some((m) => m.id === item.id)) {
      sessionMistakes.push(item);
    }

    if (settings.auto_play_audio !== "false") {
      say(item.target_text);
    }

    // Keep sidebar badges, app badge, and iPhone widget up to date after every answered drill
    refresh({ silent: true }).catch(() => {});
    syncWidgetToGist(lang).catch(() => {});
    draw();
  }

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

  resetCardState(false);
  draw();
}
