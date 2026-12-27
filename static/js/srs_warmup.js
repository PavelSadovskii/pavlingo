import { api } from "./api.js";
import { speakText, stopSpeaking } from "./speech.js";
import { syncWidgetToGist } from "./widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

/**
 * Quizlet-style Spaced Repetition (SM-2) Memory Warm-up Modal.
 * Reviews ONLY words & textbook phrases the user has ALREADY studied!
 * Supports 2 instant modes:
 *  - 'quiz' (4-choice Quizlet Learn)
 *  - 'flip' (Quizlet Flashcard with SM-2 Again/Hard/Good/Easy intervals)
 */
export async function openSrsWarmupModal({
  lang = "en",
  settings = {},
  includeRecent = false,
  limit = 7,
  onComplete = null,
  toast = () => {},
} = {}) {
  const res = await api.getSrsWarmup({ lang, limit, includeRecent });
  const items = res.items || [];
  if (!items.length) {
    if (includeRecent) {
      toast("Пока нет пройденных слов или фраз — пройдите пару заданий в учебнике или словаре!");
    }
    return false;
  }

  // Ensure single modal instance
  document.getElementById("srs-warmup-backdrop")?.remove();

  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  const ttsVoice = lang === "de" ? (settings.tts_voice_de || "") : (settings.tts_voice_en || "");
  const ttsRate = Number(settings.tts_rate || 1.0);
  const say = (txt) => speakText(txt, { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice });

  const backdrop = document.createElement("div");
  backdrop.id = "srs-warmup-backdrop";
  backdrop.className = "modal-backdrop";
  document.body.appendChild(backdrop);

  let mode = "quiz"; // "quiz" | "flip"
  let idx = 0;
  let flipped = false;
  let quizChosen = null;
  let reviewed = 0;
  let remembered = 0;
  let autoStartup = settings.startup_srs_warmup !== "false";

  const close = () => {
    stopSpeaking();
    try {
      sessionStorage.setItem("pavlingo_warmup_dismissed", "1");
    } catch (_) {}
    backdrop.remove();
    if (reviewed > 0 && onComplete) onComplete();
  };

  function render() {
    if (idx >= items.length) {
      const pct = reviewed ? Math.round((remembered / reviewed) * 100) : 100;
      backdrop.innerHTML = `
        <div class="modal-sheet warmup-sheet" style="text-align:center;">
          <div style="font-size:44px; margin-bottom:6px;">🧠</div>
          <div style="display:flex; justify-content:center; gap:7px; flex-wrap:wrap; margin-bottom:10px;">
            <span class="pill green">Повторено: ${reviewed}</span>
            <span class="pill blue">Уверенно: ${pct}%</span>
            <span class="pill indigo">SM-2 обновлён</span>
          </div>
          <h3 style="margin:0 0 6px; font-size:21px;">Разминка памяти завершена!</h3>
          <p style="margin:0 0 18px; font-size:13.5px; color:var(--text-secondary);">
            Интервалы повторения пересчитаны: сложные фразы вернутся быстрее, а уверенные — через несколько дней. Все ${reviewed} карточек пошли в зачёт дня!
          </p>
          <div style="display:flex; gap:8px; justify-content:center; flex-wrap:wrap;">
            <button class="btn primary" id="wu-finish-btn">Отлично, к учёбе →</button>
          </div>
        </div>`;
      syncWidgetToGist(lang, { force: true }).catch(() => {});
      backdrop.querySelector("#wu-finish-btn")?.addEventListener("click", close);
      return;
    }

    const item = items[idx];
    const pct = Math.round((idx / items.length) * 100);
    const kindBadge = item.kind === "exercise" ? "📖 Фраза из учебника" : "📚 Слово / оборот";

    backdrop.innerHTML = `
      <div class="modal-sheet warmup-sheet">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:10px;">
          <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
            <span class="pill indigo">🧠 Повторение (SRS)</span>
            <span style="font-size:12.5px; font-weight:700; color:var(--text-secondary); font-variant-numeric:tabular-nums;">${idx + 1} / ${items.length}</span>
          </div>
          <button type="button" class="btn ghost sm" id="wu-close-btn">Позже ✕</button>
        </div>

        <div class="progress-track" style="height:6px; margin-bottom:12px;">
          <div class="progress-fill green" style="width:${Math.max(5, pct)}%;"></div>
        </div>

        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:12px;">
          <div class="segmented" style="padding:3px;">
            <button type="button" class="seg-btn ${mode === "quiz" ? "active" : ""}" data-wu-mode="quiz" style="padding:5px 10px; font-size:12.5px;">🎯 Тест (Quizlet)</button>
            <button type="button" class="seg-btn ${mode === "flip" ? "active" : ""}" data-wu-mode="flip" style="padding:5px 10px; font-size:12.5px;">🃏 Карточка (Flip)</button>
          </div>
          <span class="pill" style="font-size:11.5px;">${kindBadge}</span>
        </div>

        ${
          mode === "quiz"
            ? `
          <div class="warmup-card-box">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px;">
              <span style="font-size:12px; color:var(--text-secondary);">${escapeHtml(item.tag)} • ${escapeHtml(item.level)}</span>
              <button type="button" class="chip-btn" id="wu-speak-btn">🔊 Слушать</button>
            </div>
            <div class="warmup-front-text">${escapeHtml(item.front)}</div>
            <div style="display:flex; flex-direction:column; gap:8px; margin-top:14px;">
              ${(item.options || [])
                .map((opt, oIdx) => {
                  let cls = "dq-choice-btn";
                  if (quizChosen !== null) {
                    if (opt.is_correct) cls += " correct";
                    else if (oIdx === quizChosen) cls += " wrong";
                  }
                  return `
                    <button type="button" class="${cls}" data-wu-opt="${oIdx}" ${quizChosen !== null ? "disabled" : ""} style="padding:11px 13px; font-size:14px;">
                      <span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span>
                      <span>${escapeHtml(opt.label)}</span>
                    </button>`;
                })
                .join("")}
            </div>
            ${
              quizChosen !== null
                ? `
              <div style="margin-top:12px; padding-top:10px; border-top:1px solid var(--border-hairline); display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                <div style="font-size:12.5px; color:var(--text-secondary); flex:1;">
                  ${item.example_en ? `💬 ${escapeHtml(item.example_en)}` : "Интервал повторения обновлён по SM-2."}
                </div>
                <button type="button" class="btn primary sm" id="wu-next-btn">${idx + 1 >= items.length ? "Завершить →" : "Дальше →"}</button>
              </div>`
                : ""
            }
          </div>`
            : `
          <div class="warmup-card-box" id="wu-flip-box" style="cursor:pointer; text-align:center; min-height:210px; display:flex; flex-direction:column; justify-content:center; align-items:center;">
            <div style="font-size:12px; color:var(--text-secondary); margin-bottom:8px;">${escapeHtml(item.tag)} • ${escapeHtml(item.level)}</div>
            <div class="warmup-front-text" style="text-align:center;">${escapeHtml(item.front)}</div>
            <button type="button" class="chip-btn" id="wu-speak-btn" style="margin-top:10px;">🔊 Озвучить</button>
            ${
              flipped
                ? `
              <div style="margin-top:14px; padding-top:12px; border-top:1px solid var(--border-hairline); width:100%;">
                <div style="font-size:17px; font-weight:700; color:var(--accent);">${escapeHtml(item.back)}</div>
                ${item.example_en ? `<div style="font-size:12.5px; color:var(--text-secondary); margin-top:6px;">${escapeHtml(item.example_en)}</div>` : ""}
              </div>`
                : `<div style="margin-top:16px; font-size:13px; color:var(--text-tertiary);">Нажмите на карточку, чтобы проверить себя</div>`
            }
          </div>
          ${
            flipped
              ? `
            <div class="srs-rating-grid" style="margin-top:12px;">
              <button type="button" class="srs-btn again" data-wu-q="1">Снова<small>Сегодня</small></button>
              <button type="button" class="srs-btn hard" data-wu-q="2">Трудно<small>1–2 дн</small></button>
              <button type="button" class="srs-btn good" data-wu-q="3">Хорошо<small>4+ дн</small></button>
              <button type="button" class="srs-btn easy" data-wu-q="4">Легко<small>7+ дн</small></button>
            </div>`
              : `<button type="button" class="btn primary" id="wu-reveal-btn" style="width:100%; margin-top:12px;">Показать перевод</button>`
          }`
        }

        <div style="margin-top:12px; display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; font-size:12px; color:var(--text-tertiary);">
          <label style="display:flex; align-items:center; gap:6px; cursor:pointer;">
            <input type="checkbox" id="wu-auto-toggle" ${autoStartup ? "checked" : ""} />
            <span>Показывать при запуске, если есть что повторить</span>
          </label>
        </div>
      </div>`;

    backdrop.querySelector("#wu-close-btn")?.addEventListener("click", close);
    backdrop.querySelector("#wu-speak-btn")?.addEventListener("click", (e) => {
      e.stopPropagation();
      say(item.front);
    });

    backdrop.querySelectorAll("[data-wu-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        mode = btn.getAttribute("data-wu-mode");
        flipped = false;
        quizChosen = null;
        render();
      });
    });

    backdrop.querySelector("#wu-auto-toggle")?.addEventListener("change", (e) => {
      autoStartup = e.target.checked;
      api.saveSettings({ startup_srs_warmup: autoStartup ? "true" : "false" }).catch(() => {});
    });

    if (mode === "quiz") {
      backdrop.querySelectorAll("[data-wu-opt]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          if (quizChosen !== null) return;
          const oIdx = Number(btn.getAttribute("data-wu-opt"));
          quizChosen = oIdx;
          const isOk = Boolean(item.options?.[oIdx]?.is_correct);
          reviewed += 1;
          if (isOk) remembered += 1;
          await api.reviewSrsItem({ kind: item.kind, id: item.id, quality: isOk ? 3 : 1, language_code: lang }).catch(() => {});
          if (settings.auto_play_audio !== "false") say(item.front);
          render();
        });
      });
      backdrop.querySelector("#wu-next-btn")?.addEventListener("click", () => {
        idx += 1;
        quizChosen = null;
        flipped = false;
        render();
      });
    } else {
      backdrop.querySelector("#wu-flip-box")?.addEventListener("click", () => {
        if (!flipped) {
          flipped = true;
          if (settings.auto_play_audio !== "false") say(item.front);
          render();
        }
      });
      backdrop.querySelector("#wu-reveal-btn")?.addEventListener("click", () => {
        flipped = true;
        if (settings.auto_play_audio !== "false") say(item.front);
        render();
      });
      backdrop.querySelectorAll("[data-wu-q]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const q = Number(btn.getAttribute("data-wu-q"));
          reviewed += 1;
          if (q >= 3) remembered += 1;
          await api.reviewSrsItem({ kind: item.kind, id: item.id, quality: q, language_code: lang }).catch(() => {});
          idx += 1;
          flipped = false;
          render();
        });
      });
    }
  }

  backdrop.addEventListener("click", (e) => {
    if (e.target === backdrop) close();
  });

  render();
  return true;
}
