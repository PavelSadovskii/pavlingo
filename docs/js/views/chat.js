import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { createSpeechRecognizer, isSpeechRecognitionSupported, speakText, stopSpeaking } from "../speech.js";
import { syncWidgetToGist } from "../widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

export async function renderChat(root, ctx) {
  const { data, params = {}, toast, openWordModal, refresh } = ctx;
  const lang = data.language;
  const settings = data.settings;
  const scenarios = data.scenarios || [];
  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  const ttsVoice = lang === "de" ? (settings.tts_voice_de || "") : (settings.tts_voice_en || "");
  const ttsRate = Number(settings.tts_rate || 1.0);

  const preferredSc = params.scenarioId ? scenarios.find((s) => s.id === params.scenarioId) : null;
  let activeScenario = preferredSc || scenarios[0] || null;
  let activeLevel = params.level || activeScenario?.default_level || "B1";
  let targetTopicTitle = params.topicTitle || "";
  let targetVocab = Array.isArray(params.targetVocab) ? params.targetVocab.filter(Boolean) : [];
  let usedTargetVocab = new Set();
  let session = null;
  let messages = [];
  let sending = false;
  let isRecording = false;
  let recognizer = null;
  let revealedTranslations = new Set();
  let lastHint = activeScenario?.starter_hint || "";

  function checkUsedTargets(userText) {
    const low = String(userText || "").toLowerCase();
    for (const phrase of targetVocab) {
      const words = phrase.toLowerCase().replace(/[^a-zäöüß'\s-]/g, " ").split(/\s+/).filter((w) => w.length >= 3);
      if (!words.length) continue;
      if (low.includes(phrase.toLowerCase()) || words.every((w) => low.includes(w.slice(0, Math.max(3, w.length - 2))))) {
        usedTargetVocab.add(phrase);
      }
    }
  }

  async function startScenario(sc, lvl = sc.default_level || "B1") {
    activeScenario = sc;
    activeLevel = lvl;
    revealedTranslations.clear();
    const res = await api.createChatSession({ language_code: lang, scenario_id: sc.id, level: lvl });
    session = res.session;
    messages = res.messages || [];
    lastHint = messages[0]?.feedback?.hint_for_next_turn || sc.starter_hint || "";
    draw();
    if (settings.auto_play_audio !== "false" && messages[0]?.content) {
      speakText(messages[0].content, { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice });
    }
  }

  function renderFeedbackCard(fb = {}) {
    if (!fb || (!fb.corrections?.length && !fb.native_alternative && !fb.score)) return "";
    const corrs = fb.corrections || [];
    return `
      <div class="chat-feedback-card">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap;">
          <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap;">
            ${fb.score ? `<span class="pill ${fb.score >= 85 ? "green" : "orange"}">Оценка: ${fb.score}%</span>` : ""}
            <span class="pill ${corrs.length ? "orange" : "green"}">${corrs.length ? `Правок: ${corrs.length}` : "Без ошибок ✓"}</span>
          </div>
          ${fb.praise_ru ? `<span style="font-size:12px; color:var(--text-secondary);">${escapeHtml(fb.praise_ru)}</span>` : ""}
        </div>
        ${corrs
          .map(
            (c) => `
          <div style="padding:7px 10px; border-radius:10px; background:var(--bg-elevated); border:1px solid var(--border-hairline);">
            <div><span class="diff-wrong">${escapeHtml(c.wrong)}</span> → <span class="diff-expected">${escapeHtml(c.correct)}</span> <span class="pill" style="font-size:11px;">${escapeHtml(c.category || "Грамматика")}</span></div>
            ${c.explanation_ru ? `<div style="font-size:12.5px; color:var(--text-secondary); margin-top:4px;">${escapeHtml(c.explanation_ru)}</div>` : ""}
          </div>`
          )
          .join("")}
        ${
          fb.native_alternative
            ? `
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap;">
            <div><span style="font-size:11.5px; color:var(--text-secondary);">Как скажет носитель:</span> <strong>${escapeHtml(fb.native_alternative)}</strong></div>
            <button class="chip-btn" data-speak-text="${escapeHtml(fb.native_alternative)}">🔊</button>
          </div>`
            : ""
        }
      </div>`;
  }

  function draw() {
    const aiBadge =
      settings.has_gemini_key && settings.ai_provider === "gemini"
        ? `<span class="pill green">✦ Gemini Live</span>`
        : settings.ai_provider === "ollama"
        ? `<span class="pill blue">✦ Ollama Local</span>`
        : `<span class="pill orange">Smart Offline (подключите Gemini для свободного чата)</span>`;

    root.innerHTML = `
      <div class="page-header" style="margin-bottom:16px;">
        <div>
          <h1 class="page-title">AI Разговор и ролевые игры</h1>
          <p class="page-subtitle">Говорите голосом или пишите — получайте мгновенный разбор и естественные формулировки носителей</p>
        </div>
        ${aiBadge}
      </div>

      <div class="chat-layout">
        <!-- Left Scenarios Sidebar -->
        <div style="display:flex; flex-direction:column; gap:12px;">
          <div class="card" style="padding:14px;">
            <div style="font-size:12.5px; font-weight:700; color:var(--text-secondary); text-transform:uppercase; letter-spacing:0.04em; margin-bottom:10px;">
              Сценарии (${scenarios.length})
            </div>
            <div class="scenario-list">
              ${scenarios
                .map(
                  (sc) => `
                <button class="scenario-btn ${activeScenario?.id === sc.id ? "active" : ""}" data-sc-id="${escapeHtml(sc.id)}">
                  <span class="scenario-emoji">${sc.emoji || "💬"}</span>
                  <div style="min-width:0;">
                    <div style="font-weight:700; font-size:13.5px; display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                      <span>${escapeHtml(sc.title)}</span>
                    </div>
                    <div style="font-size:12px; color:var(--text-secondary); margin-top:2px;">${escapeHtml(sc.subtitle)}</div>
                  </div>
                </button>`
                )
                .join("")}
            </div>
          </div>

          <div class="card" style="padding:14px;">
            <div style="font-size:12.5px; font-weight:700; color:var(--text-secondary); margin-bottom:8px;">Уровень собеседника</div>
            <div class="segmented" style="width:100%; justify-content:space-between;" id="chat-level-seg">
              ${["A2", "B1", "B2", "C1"]
                .map((lv) => `<button class="seg-btn ${activeLevel === lv ? "active" : ""}" style="flex:1; justify-content:center; padding:6px 4px;" data-lvl="${lv}">${lv}</button>`)
                .join("")}
            </div>
          </div>
        </div>

        <!-- Right Chat Window -->
        <div class="chat-window">
          <div class="chat-header">
            <div>
              <div style="font-weight:700; font-size:16px;">${activeScenario ? `${activeScenario.emoji} ${escapeHtml(activeScenario.title)}` : "Выберите сценарий"}</div>
              <div style="font-size:12.5px; color:var(--text-secondary);">Уровень ${escapeHtml(activeLevel)} • Нажмите на слово или «+ В словарь», чтобы сохранить</div>
            </div>
            <button class="btn secondary sm" id="restart-chat-btn">Новый диалог</button>
          </div>

          ${
            targetVocab.length
              ? `<div style="padding:10px 16px; background:var(--accent-soft); border-bottom:1px solid var(--border-hairline);">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:6px; font-size:12.5px;">
                    <strong>🎯 Вывод лексики в речь${targetTopicTitle ? `: ${escapeHtml(targetTopicTitle)}` : ""}</strong>
                    <span class="pill ${usedTargetVocab.size >= targetVocab.length ? "green" : "blue"}">Использовано: ${usedTargetVocab.size}/${targetVocab.length}</span>
                  </div>
                  <div style="display:flex; flex-wrap:wrap; gap:6px;">
                    ${targetVocab
                      .map((phrase) => {
                        const hit = usedTargetVocab.has(phrase);
                        return `<button type="button" class="chip-btn" data-speak-text="${escapeHtml(phrase)}" style="${hit ? "background:var(--green-soft); color:var(--green); border-color:var(--green); font-weight:700;" : ""}" title="Нажмите, чтобы прослушать произношение">
                          ${hit ? "✓ " : "🔊 "}${escapeHtml(phrase)}
                        </button>`;
                      })
                      .join("")}
                  </div>
                </div>`
              : ""
          }

          <div class="chat-messages" id="chat-messages">
            ${messages
              .map((m) => {
                const isAsst = m.role === "assistant";
                const showTrans = revealedTranslations.has(m.id);
                const vocab = m.feedback?.suggested_vocab || [];
                return `
                <div class="chat-bubble-wrap ${m.role}">
                  <div class="chat-bubble">
                    <div>${escapeHtml(m.content)}</div>
                    ${
                      isAsst
                        ? `
                      <div style="display:flex; align-items:center; gap:8px; margin-top:8px; flex-wrap:wrap;">
                        <button class="chip-btn" data-speak-text="${escapeHtml(m.content)}">🔊 Озвучить</button>
                        ${
                          m.translation_ru
                            ? `<button class="chip-btn" data-toggle-trans="${m.id}">${showTrans ? "Скрыть перевод" : "Показать перевод"}</button>`
                            : ""
                        }
                      </div>
                      ${showTrans && m.translation_ru ? `<div style="margin-top:8px; padding-top:8px; border-top:1px solid var(--border-hairline); font-size:13.5px; color:var(--text-secondary);">${escapeHtml(m.translation_ru)}</div>` : ""}
                      ${
                        vocab.length
                          ? `<div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:8px;">
                              ${vocab
                                .map(
                                  (v) =>
                                    `<button class="chip-btn" data-save-vocab="${escapeHtml(v.term)}" data-save-ru="${escapeHtml(v.translation_ru || "")}">+ ${escapeHtml(v.term)}</button>`
                                )
                                .join("")}
                            </div>`
                          : ""
                      }`
                        : ""
                    }
                  </div>
                  ${!isAsst ? renderFeedbackCard(m.feedback) : ""}
                </div>`;
              })
              .join("")}
            ${sending ? `<div class="chat-bubble-wrap assistant"><div class="chat-bubble" style="opacity:0.7;">Печатает и анализирует ответ...</div></div>` : ""}
          </div>

          ${
            lastHint
              ? `<div style="padding:8px 16px; background:var(--bg-subtle); border-top:1px solid var(--border-hairline); display:flex; align-items:center; justify-content:space-between; gap:10px; font-size:13px;">
                  <span style="color:var(--text-secondary);">💡 <strong>Подсказка:</strong> ${escapeHtml(lastHint)}</span>
                  <button class="chip-btn" id="use-hint-btn">Вставить</button>
                </div>`
              : ""
          }

          <div class="chat-composer">
            <button class="icon-btn ${isRecording ? "recording" : ""}" id="chat-mic-btn"
              style="${isRecording ? "background:var(--red); color:#fff; border-color:var(--red);" : "background:var(--accent-soft); color:var(--accent); border-color:transparent;"}"
              title="Говорить голосом">
              ${ICONS.mic}
            </button>
            <input type="text" class="chat-input" id="chat-input" placeholder="${isRecording ? "Слушаю вас..." : "Ответьте голосом или текстом..."}" ${sending ? "disabled" : ""} />
            <button class="btn primary" id="chat-send-btn" ${sending ? "disabled" : ""}>Отправить</button>
          </div>
        </div>
      </div>
    `;

    // Scroll to bottom
    const msgBox = root.querySelector("#chat-messages");
    if (msgBox) msgBox.scrollTop = msgBox.scrollHeight;

    // Bind events
    root.querySelectorAll("[data-sc-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sc = scenarios.find((s) => s.id === btn.getAttribute("data-sc-id"));
        if (sc) startScenario(sc, activeLevel);
      });
    });

    root.querySelectorAll("#chat-level-seg [data-lvl]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeLevel = btn.getAttribute("data-lvl");
        if (activeScenario) startScenario(activeScenario, activeLevel);
      });
    });

    root.querySelector("#restart-chat-btn")?.addEventListener("click", () => {
      if (activeScenario) startScenario(activeScenario, activeLevel);
    });

    root.querySelectorAll("[data-speak-text]").forEach((btn) => {
      btn.addEventListener("click", () => speakText(btn.getAttribute("data-speak-text"), { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice }));
    });

    root.querySelectorAll("[data-toggle-trans]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = Number(btn.getAttribute("data-toggle-trans"));
        if (revealedTranslations.has(id)) revealedTranslations.delete(id);
        else revealedTranslations.add(id);
        draw();
      });
    });

    root.querySelectorAll("[data-save-vocab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        openWordModal({
          term: btn.getAttribute("data-save-vocab"),
          translation_ru: btn.getAttribute("data-save-ru"),
          topic_tag: activeScenario?.title || "AI Чат",
        });
      });
    });

    const input = root.querySelector("#chat-input");
    root.querySelector("#use-hint-btn")?.addEventListener("click", () => {
      if (input && lastHint) {
        input.value = lastHint;
        input.focus();
      }
    });

    async function sendCurrent() {
      const text = (input?.value || "").trim();
      if (!text || !session || sending) return;
      sending = true;
      checkUsedTargets(text);
      messages.push({ id: Date.now(), role: "user", content: text, feedback: {} });
      draw();
      try {
        const res = await api.sendChatMessage(session.id, text);
        messages.pop();
        messages.push(res.user_message, res.assistant_message);
        lastHint = res.assistant_message?.feedback?.hint_for_next_turn || "";
        if (settings.auto_play_audio !== "false" && res.assistant_message?.content) {
          speakText(res.assistant_message.content, { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice });
        }
        refresh({ silent: true });
        syncWidgetToGist(lang).catch(() => {});
      } catch (err) {
        toast(`Ошибка чата: ${err.message}`);
      } finally {
        sending = false;
        draw();
        root.querySelector("#chat-input")?.focus();
      }
    }

    root.querySelector("#chat-send-btn")?.addEventListener("click", sendCurrent);
    input?.addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        sendCurrent();
      }
    });

    root.querySelector("#chat-mic-btn")?.addEventListener("click", () => {
      if (!isSpeechRecognitionSupported()) {
        toast("Распознавание речи не поддерживается в этом браузере. Используйте Chrome/Safari.");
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
          const inp = root.querySelector("#chat-input");
          if (inp) inp.value = txt;
        },
        onFinal: (txt) => {
          const inp = root.querySelector("#chat-input");
          if (inp) inp.value = txt;
        },
        onError: (e) => {
          toast(`Микрофон: ${e}`);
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
  }

  ctx.onCleanup(() => {
    stopSpeaking();
    if (recognizer) try { recognizer.abort(); } catch (_) {}
  });

  if (activeScenario) {
    await startScenario(activeScenario, activeLevel);
  } else {
    root.innerHTML = `<div class="card empty-card">Для этого языка пока нет сценариев.</div>`;
  }
}
