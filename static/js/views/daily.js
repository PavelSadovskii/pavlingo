import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { speakText, stopSpeaking } from "../speech.js";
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
  if (!matches.length) return { sentence: item.cloze_sentence || "___", answer: item.cloze_answer || text };
  const freshMeaningful = matches.filter((x) => !avoidWords.has(x.word.toLowerCase()) && (x.word.length >= 4 || !TRIVIAL_SKIP.has(x.word.toLowerCase())));
  const freshAny = matches.filter((x) => !avoidWords.has(x.word.toLowerCase()));
  const pool = freshMeaningful.length ? freshMeaningful : freshAny.length ? freshAny : matches;
  const picked = pool[Math.floor(Math.random() * pool.length)];
  return { sentence: text.slice(0, picked.index) + "___" + text.slice(picked.end), answer: picked.word };
}

function renderClickableWords(sentence) {
  return String(sentence || "").replace(/([A-Za-zÄÖÜäöüß'-]{2,})/g, (w) => {
    const safe = escapeHtml(w);
    return `<span class="clickable-word" data-quick-word="${safe}" title="Добавить «${safe}» в словарь">${safe}</span>`;
  });
}

function buildSmartHint(item, tType, currentCloze) {
  const parts = [];
  if (tType === "dictation") {
    if (item.prompt_ru) parts.push(`Перевод: ${item.prompt_ru}`);
    if (item.hint) parts.push(`Ключевые слова: ${item.hint}`);
    if (!parts.length && item.target_text) {
      const words = item.target_text.trim().split(/\s+/);
      parts.push(`Начало фразы: «${words.slice(0, 2).join(" ")} ...» (${words.length} сл.)`);
    }
  } else if (tType === "cloze") {
    const ans = (currentCloze?.answer || "").trim();
    if (ans) {
      parts.push(`Слово на «${ans[0]}…», длина: ${ans.length} букв`);
    }
    if (item.hint) parts.push(item.hint);
  } else if (tType === "builder") {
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

const TYPE_META = {
  vocab_choice: { label: "🎴 Слово / коллокация (SRS)", pill: "blue" },
  cloze: { label: "🧩 Заполни пропуск", pill: "indigo" },
  builder: { label: "🧱 Собери фразу", pill: "purple" },
  dictation: { label: "🎧 На слух (диктант)", pill: "orange" },
  typing: { label: "⌨️ Перевод RU → EN", pill: "blue" },
  weak_spot: { label: "🔁 Работа над ошибкой", pill: "red" },
};

export async function renderDailyQuest(root, ctx) {
  const { data, params = {}, navigate, toast, refresh, openWordModal } = ctx;
  const lang = data.language;
  const settings = data.settings;
  const gp = data.goal_progress || { daily_target: 30, daily_done: 0, daily_remaining: 30 };
  const hasGemini = Boolean(settings.has_gemini_key && settings.ai_provider === "gemini");
  const ttsLang = lang === "de" ? settings.tts_accent_de || "de-DE" : settings.tts_accent_en || "en-US";
  const ttsVoice = lang === "de" ? settings.tts_voice_de || "" : settings.tts_voice_en || "";
  const ttsRate = Number(settings.tts_rate || 1.0);
  const say = (txt, rateOverride = ttsRate) => speakText(txt, { lang: ttsLang, rate: rateOverride, voiceName: ttsVoice });

  const requestedCount = Number(params.count || (gp.daily_remaining > 0 ? gp.daily_remaining : gp.daily_target || 30));
  const isBonus = Boolean(params.isBonus);

  root.innerHTML = `<div class="loading-state"><div class="spinner"></div><p>Собираем дневную тренировку (${requestedCount} разных заданий)...</p></div>`;
  const qRes = await api.getDailyQuest({ lang, count: requestedCount });
  let items = qRes.items || [];

  if (!items.length) {
    root.innerHTML = `
      <div class="practice-container">
        <div class="card empty-card">
          <h2>Не удалось собрать задания</h2>
          <p>Откройте раздел Курсы или Словарь для тренировки.</p>
          <button class="btn primary" id="dq-home">На главную</button>
        </div>
      </div>`;
    root.querySelector("#dq-home")?.addEventListener("click", () => navigate("dashboard"));
    return;
  }

  let idx = 0;
  let isMistakeRound = false;
  let combo = 0;
  let sessionXp = 0;
  let sessionCorrect = 0;
  let sessionTotal = 0;
  let mistakes = [];
  const sessionRemediations = new Map(); // topic_id -> { ...rem, count }
  let checkedResult = null;
  let chosenOptionIdx = null;
  let selectedTiles = [];
  let poolTiles = [];
  let currentCloze = { sentence: "", answer: "" };
  const usedClozeByItem = new Map();
  let showHint = false;
  let skipAudioForSession = false;
  let draftText = "";

  ctx.onCleanup(() => stopSpeaking());

  function effectiveType(item) {
    if (skipAudioForSession && item.task_type === "dictation") return "cloze";
    return item.task_type;
  }

  function resetCard(forceNewBlank = false) {
    checkedResult = null;
    chosenOptionIdx = null;
    selectedTiles = [];
    showHint = false;
    draftText = "";
    stopSpeaking();
    const item = items[idx];
    if (!item) return;
    const tType = effectiveType(item);
    if (tType === "builder") {
      poolTiles = shuffleWords(item.target_text);
    } else if (tType === "cloze") {
      const avoid = usedClozeByItem.get(item.id) || new Set();
      currentCloze = buildDynamicCloze(item, avoid, forceNewBlank || isMistakeRound);
    } else if (tType === "dictation") {
      setTimeout(() => say(item.target_text), 220);
    } else if (tType === "vocab_choice" && item.direction === "en_to_ru") {
      if (settings.auto_play_audio !== "false") setTimeout(() => say(item.term), 220);
    }
  }

  function renderDiffTokens(diff = []) {
    return diff
      .map((op) => {
        if (op.type === "equal") return renderClickableWords(op.text);
        if (op.type === "replace") return `<span class="diff-wrong">${escapeHtml(op.user)}</span><span class="diff-expected">${renderClickableWords(op.expected)}</span>`;
        if (op.type === "extra") return `<span class="diff-wrong">${escapeHtml(op.user)}</span>`;
        if (op.type === "missing") return `<span class="diff-expected">+ ${renderClickableWords(op.expected)}</span>`;
        return "";
      })
      .join(" ");
  }

  async function renderCompletion() {
    await refresh({ silent: true });
    const freshBoot = await api.bootstrap(lang);
    const fg = freshBoot.goal_progress || gp;
    updateAppBadge(fg);

    // Fire-and-forget automatic GitHub Gist sync for iPhone widget if configured
    let gistSynced = false;
    if (freshBoot.settings?.has_gist_token) {
      syncWidgetToGist(lang, { force: true }).then(() => {}).catch(() => {});
      gistSynced = true;
    }

    const widgetPayload = await api.getWidgetPayload(lang);
    const scriptableUrl = buildScriptableSyncUrl(widgetPayload);
    const accPct = sessionTotal ? Math.round((sessionCorrect / sessionTotal) * 100) : 100;

    root.innerHTML = `
      <div class="practice-container">
        <div class="card practice-card" style="text-align:center;">
          <div style="font-size:54px; margin-bottom:6px;">${fg.daily_completed ? "🏆" : "🎉"}</div>
          <div style="display:flex; justify-content:center; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
            <span class="pill green">+${sessionXp} XP</span>
            <span class="pill blue">Точность: ${accPct}%</span>
            <span class="pill orange">🔥 Страйк: ${freshBoot.streak} дн.</span>
            <span class="pill indigo">Сегодня: ${fg.daily_done} / ${fg.daily_target}</span>
          </div>

          <h1 class="page-title" style="margin-bottom:8px;">
            ${fg.daily_completed ? "Дневное задание выполнено!" : "Отличная серия!"}
          </h1>
          <p class="page-subtitle" style="max-width:520px; margin:0 auto 18px;">
            ${
              fg.daily_completed
                ? `Вы выполнили план на сегодня (${fg.daily_done} заданий) и защитили страйк! Теперь можно дополнительно позаниматься любым разделом на выбор.`
                : `До закрытия дневной нормы осталось ещё ${fg.daily_remaining} заданий.`
            }
          </p>

          <!-- Updated Goal Countdown Mini-Banner -->
          <div class="dq-goal-summary">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:8px;">
              <strong>🎯 ${escapeHtml(fg.title)}</strong>
              <span class="pill blue">${fg.overall_pct}% выполнено</span>
            </div>
            <div class="progress-track" style="height:8px; margin-bottom:10px;">
              <div class="progress-fill green" style="width:${fg.overall_pct}%;"></div>
            </div>
            <div style="font-size:13px; color:var(--text-secondary);">
              ⏳ До цели осталось: <strong>${fg.hours_left} ч</strong> • <strong>${fg.words_left}</strong> слов/оборотов • <strong>${fg.topics_left}</strong> тем • <strong>${fg.drills_left}</strong> фраз
            </div>
          </div>

          <!-- Adaptive Remediation Recommendations Based on Mistakes Made in This Session -->
          ${
            sessionRemediations.size > 0
              ? `<div class="dq-goal-summary" style="border-color:rgba(255,149,0,0.4); background:var(--orange-soft); margin-top:12px;">
                  <div style="font-weight:700; font-size:13.5px; margin-bottom:8px;">🎯 Авто-рекомендация: закрепите темы, где были ошибки</div>
                  <div style="display:flex; flex-direction:column; gap:8px;">
                    ${Array.from(sessionRemediations.values())
                      .map(
                        (r) => `
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; padding:8px 10px; border-radius:10px; background:var(--bg-elevated);">
                        <div style="font-size:13px;">
                          <span class="pill red" style="margin-right:6px;">${escapeHtml(r.category)} (${r.count})</span>
                          <strong>${escapeHtml(r.unit_label)}</strong>
                        </div>
                        <div style="display:flex; gap:6px;">
                          <button class="chip-btn" data-rem-theory="${escapeHtml(r.topic_id)}">📖 Теория</button>
                          <button class="chip-btn" data-rem-drill="${escapeHtml(r.topic_id)}" data-rem-mode="${escapeHtml(r.practice_mode || "cloze")}" style="color:var(--accent); font-weight:700;">⚡ Закрепить</button>
                        </div>
                      </div>`
                      )
                      .join("")}
                  </div>
                </div>`
              : ""
          }

          <div style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap; margin-top:18px;">
            ${
              !fg.daily_completed
                ? `<button class="btn primary lg" id="dq-finish-rest">▶ Добить оставшиеся ${fg.daily_remaining}</button>`
                : `<button class="btn primary lg" id="dq-bonus-10">⚡ Ещё +10 микс-заданий</button>`
            }
            <a class="btn secondary lg" href="${escapeHtml(scriptableUrl)}" id="dq-widget-sync">
              📲 ${gistSynced ? "Виджет iPhone синхронизирован" : "Обновить виджет iPhone"}
            </a>
            <button class="btn ghost lg" id="dq-go-home">На главную</button>
          </div>
        </div>

        <!-- Free Practice Choice After Daily Quest -->
        <div class="section-title" style="margin-top:24px;">
          <span>Чем позаниматься дополнительно?</span>
          <span class="pill green">Свободный выбор</span>
        </div>
        <div class="grid-3">
          <div class="card interactive plan-card" data-next="srs">
            <div class="plan-card-top">
              <div class="plan-icon" style="background:var(--accent-soft); color:var(--accent);">${ICONS.cards}</div>
              <span class="pill blue">${freshBoot.stats.vocab_due} слов</span>
            </div>
            <div class="plan-title">Карточки словаря (SRS)</div>
            <div class="plan-meta">Глубокое повторение терминов и коллокаций</div>
          </div>
          <div class="card interactive plan-card" data-next="chat">
            <div class="plan-card-top">
              <div class="plan-icon" style="background:var(--purple-soft); color:var(--purple);">${ICONS.mic}</div>
              <span class="pill purple">Speaking</span>
            </div>
            <div class="plan-title">Живой диалог с AI</div>
            <div class="plan-meta">JKU Office Hours, интервью и повседневная речь</div>
          </div>
          <div class="card interactive plan-card" data-next="writing">
            <div class="plan-card-top">
              <div class="plan-icon" style="background:var(--indigo-soft); color:var(--indigo);">${ICONS.pen}</div>
              <span class="pill indigo">B2 → C1</span>
            </div>
            <div class="plan-title">Академическое письмо</div>
            <div class="plan-meta">Эссе, абзацы и подготовка к Thesis</div>
          </div>
          <div class="card interactive plan-card" data-next="courses">
            <div class="plan-card-top">
              <div class="plan-icon" style="background:var(--green-soft); color:var(--green);">${ICONS.book}</div>
              <span class="pill green">Курсы</span>
            </div>
            <div class="plan-title">Выбрать тему / JKU AI</div>
            <div class="plan-meta">Точечная грамматика и лекции университета</div>
          </div>
          <div class="card interactive plan-card" data-next="practice">
            <div class="plan-card-top">
              <div class="plan-icon" style="background:var(--orange-soft); color:var(--orange);">${ICONS.keyboard}</div>
              <span class="pill orange">Режимы</span>
            </div>
            <div class="plan-title">Тренажёр фраз</div>
            <div class="plan-meta">Только диктант, только письмо или голос</div>
          </div>
          <div class="card interactive plan-card" data-next="studio">
            <div class="plan-card-top">
              <div class="plan-icon" style="background:var(--accent-soft); color:var(--accent);">${ICONS.upload}</div>
              <span class="pill blue">PDF</span>
            </div>
            <div class="plan-title">Загрузить свой PDF</div>
            <div class="plan-meta">Сделать урок из слайдов лекции JKU</div>
          </div>
        </div>
      </div>`;

    root.querySelector("#dq-finish-rest")?.addEventListener("click", () => navigate("daily", { count: fg.daily_remaining }));
    root.querySelector("#dq-bonus-10")?.addEventListener("click", () => navigate("daily", { count: 10, isBonus: true }));
    root.querySelector("#dq-go-home")?.addEventListener("click", () => navigate("dashboard"));
    root.querySelectorAll("[data-rem-theory]").forEach((btn) => {
      btn.addEventListener("click", () => navigate("courses", { topicId: btn.getAttribute("data-rem-theory"), step: "theory" }));
    });
    root.querySelectorAll("[data-rem-drill]").forEach((btn) => {
      btn.addEventListener("click", () =>
        navigate("practice", {
          mode: "topic",
          topicId: btn.getAttribute("data-rem-drill"),
          practiceMode: btn.getAttribute("data-rem-mode") || "cloze",
        })
      );
    });
    root.querySelectorAll("[data-next]").forEach((card) => {
      card.addEventListener("click", () => {
        const dest = card.getAttribute("data-next");
        if (dest === "srs") navigate("vocabulary", { startReview: true });
        else if (dest === "practice") navigate("practice", { mode: "mixed" });
        else navigate(dest);
      });
    });
  }

  function draw() {
    if (idx >= items.length) {
      if (mistakes.length > 0 && !isMistakeRound) {
        // Duolingo-style mistake review transition screen
        root.innerHTML = `
          <div class="practice-container">
            <div class="card practice-card" style="text-align:center;">
              <div style="font-size:48px; margin-bottom:8px;">🔁</div>
              <span class="pill orange" style="margin-bottom:10px;">Закрепление ошибок • ${mistakes.length} шт.</span>
              <h1 class="page-title" style="margin-bottom:8px;">Последний рывок!</h1>
              <p class="page-subtitle" style="max-width:480px; margin:0 auto 20px;">
                Повторим <strong>${mistakes.length}</strong> заданий, где были ошибки, чтобы закрепить их в памяти (в пропусках слова поменяются местами).
              </p>
              <div style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap;">
                <button class="btn primary lg" id="dq-start-mistakes">Закрепить ошибки (${mistakes.length})</button>
                <button class="btn ghost lg" id="dq-skip-mistakes">Пропустить к итогам</button>
              </div>
            </div>
          </div>`;
        root.querySelector("#dq-start-mistakes")?.addEventListener("click", () => {
          items = [...mistakes];
          mistakes = [];
          idx = 0;
          isMistakeRound = true;
          resetCard(true);
          draw();
        });
        root.querySelector("#dq-skip-mistakes")?.addEventListener("click", () => {
          mistakes = [];
          renderCompletion();
        });
        return;
      }
      renderCompletion();
      return;
    }

    const item = items[idx];
    const tType = effectiveType(item);
    const meta = TYPE_META[tType] || { label: "Задание", pill: "blue" };
    const pct = Math.round((idx / items.length) * 100);
    const nativeSentence = item.native_variant || item.target_text || "";

    root.innerHTML = `
      <div class="practice-container">
        <div class="dq-topbar">
          <button class="icon-btn" id="dq-exit" title="Выйти на главную (прогресс сохранится)">✕</button>
          <div class="dq-progress-wrap">
            <div class="dq-progress-track">
              <div class="dq-progress-fill ${isMistakeRound ? "orange" : ""}" style="width:${Math.max(4, pct)}%;"></div>
            </div>
            <div class="dq-progress-meta">
              <span>${isMistakeRound ? "🔁 Закрепление ошибок" : isBonus ? "⚡ Бонус-раунд" : "🎯 Ежедневные задания"}: <strong>${idx + 1} / ${items.length}</strong></span>
              ${combo >= 3 ? `<span class="dq-combo">🔥 ${combo} подряд!</span>` : `<span>+${sessionXp} XP</span>`}
            </div>
          </div>
        </div>

        <div class="card practice-card">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:14px;">
            <span class="pill ${meta.pill}">${meta.label}</span>
            <span style="font-size:12.5px; color:var(--text-secondary);">${escapeHtml(item.topic_title || item.topic_tag || "")}</span>
          </div>

          ${
            tType === "vocab_choice"
              ? `
              <div style="margin-bottom:18px;">
                <div style="font-size:12.5px; color:var(--text-secondary); margin-bottom:6px;">
                  ${item.direction === "en_to_ru" ? "Выберите точный перевод выражения:" : "Как это сказать по-английски?"}
                </div>
                <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                  <div class="practice-prompt" style="margin:0;">
                    ${escapeHtml(item.direction === "en_to_ru" ? item.term : item.translation_ru)}
                  </div>
                  ${
                    item.direction === "en_to_ru"
                      ? `<button class="icon-btn" id="dq-play-vocab" title="Произнести">🔊</button>`
                      : ""
                  }
                </div>
                ${item.direction === "en_to_ru" && item.ipa ? `<div style="font-family:var(--font-mono); font-size:13px; color:var(--text-tertiary); margin-top:4px;">${escapeHtml(item.ipa)}</div>` : ""}
              </div>

              <div class="dq-choice-grid">
                ${item.options
                  .map((opt, oIdx) => {
                    let cls = "dq-choice-btn";
                    if (checkedResult) {
                      if (opt.is_correct) cls += " correct";
                      else if (oIdx === chosenOptionIdx) cls += " wrong";
                    }
                    return `
                      <button type="button" class="${cls}" data-opt-idx="${oIdx}" ${checkedResult ? "disabled" : ""}>
                        <span class="dq-choice-num">${oIdx + 1}</span>
                        <span>${escapeHtml(opt.label)}</span>
                      </button>`;
                  })
                  .join("")}
              </div>
              `
              : tType === "dictation"
              ? `
              <div style="text-align:center; padding:8px 0 18px;">
                <div style="font-size:13px; color:var(--text-secondary); margin-bottom:12px;">Прослушайте фразу и введите то, что услышали:</div>
                <div style="display:flex; justify-content:center; gap:10px; flex-wrap:wrap; margin-bottom:14px;">
                  <button class="btn primary" id="dq-play-normal">🔊 Обычная скорость</button>
                  <button class="btn secondary" id="dq-play-slow">🐢 Медленно (0.75x)</button>
                </div>
                <button class="btn ghost sm" id="dq-cant-listen">🔇 Не могу слушать сейчас (заменить на пропуск)</button>
              </div>
              <input type="text" class="answer-input" id="dq-text-input" value="${escapeHtml(draftText)}" placeholder="Введите услышанную фразу..." autocomplete="off" ${checkedResult ? "disabled" : ""} />
              `
              : tType === "cloze"
              ? `
              <div style="font-size:13px; color:var(--text-secondary); margin-bottom:6px;">${escapeHtml(item.prompt_ru)}</div>
              <div class="practice-prompt" style="font-size:21px; margin-bottom:14px;">
                ${escapeHtml(currentCloze.sentence).replace("___", '<span style="display:inline-block; min-width:95px; border-bottom:3px solid var(--accent); color:var(--accent); text-align:center; padding:0 8px;">___</span>')}
              </div>
              <input type="text" class="answer-input" id="dq-text-input" value="${escapeHtml(draftText)}" placeholder="Вставьте пропущенное слово..." autocomplete="off" ${checkedResult ? "disabled" : ""} />
              `
              : tType === "builder"
              ? `
              <div class="practice-prompt" style="margin-bottom:14px;">${escapeHtml(item.prompt_ru)}</div>
              <div class="word-bank-zone" id="dq-selected-zone">
                ${
                  selectedTiles.length
                    ? selectedTiles.map((t, i) => `<button type="button" class="word-tile" data-sel-idx="${i}" ${checkedResult ? "disabled" : ""}>${escapeHtml(t.w)}</button>`).join("")
                    : `<span style="color:var(--text-tertiary); font-size:14px; align-self:center;">Нажимайте или перетаскивайте слова сюда...</span>`
                }
              </div>
              <div class="word-pool" id="dq-pool-zone">
                ${poolTiles
                  .map((t) => {
                    const used = selectedTiles.some((s) => s.id === t.id);
                    return `<button type="button" class="word-tile ${used ? "used" : ""}" data-pool-id="${t.id}" ${checkedResult ? "disabled" : ""}>${escapeHtml(t.w)}</button>`;
                  })
                  .join("")}
              </div>
              ${!checkedResult ? `<div class="builder-dnd-hint">💡 Тап — добавить/убрать • Зажмите и перетащите слово в любое место предложения</div>` : ""}
              `
              : `
              <div class="practice-prompt" style="margin-bottom:12px;">${escapeHtml(item.prompt_ru)}</div>
              <textarea class="answer-textarea" id="dq-text-input" rows="2" placeholder="${lang === "de" ? "Переведите на немецкий..." : "Переведите на английский..."}" ${checkedResult ? "disabled" : ""}>${escapeHtml(draftText)}</textarea>
              `
          }

          ${
            showHint && !checkedResult && tType !== "vocab_choice"
              ? `<div style="margin-top:12px; padding:10px 13px; border-radius:12px; background:var(--orange-soft); border:1px solid rgba(255,149,0,0.32); color:var(--text-primary); font-size:13.5px; line-height:1.45;">
                  💡 <strong>Подсказка:</strong> ${escapeHtml(buildSmartHint(item, tType, currentCloze))}
                </div>`
              : ""
          }

          ${
            !checkedResult && tType !== "vocab_choice"
              ? `
              <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; margin-top:16px; flex-wrap:wrap;">
                <div style="display:flex; gap:8px;">
                  <button class="btn ghost sm" id="dq-hint-btn">💡 ${showHint ? "Скрыть подсказку" : "Подсказка"}</button>
                  <button class="btn ghost sm" id="dq-idk-btn">Показать ответ</button>
                </div>
                <button class="btn primary lg" id="dq-check-btn">Проверить ↵</button>
              </div>
              `
              : ""
          }

          ${
            checkedResult
              ? `
              <div class="diff-box ${checkedResult.is_correct ? "correct" : checkedResult.status === "typo" ? "typo" : "incorrect"}">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                  <strong>${checkedResult.is_correct ? "✅ Верно!" : "❌ Есть ошибка — повторим в конце!"}</strong>
                  <button class="btn primary" id="dq-next-btn" style="flex-shrink:0;">Далее →</button>
                </div>

                ${
                  tType === "vocab_choice"
                    ? `
                    <div style="margin-top:8px; font-size:15px;">
                      <strong>${escapeHtml(item.term)}</strong> — ${escapeHtml(item.translation_ru)}
                    </div>
                    ${
                      item.example_target
                        ? `<div style="margin-top:6px; font-size:13.5px; color:var(--text-secondary);">Пример: ${renderClickableWords(item.example_target)}${item.example_ru ? ` — ${escapeHtml(item.example_ru)}` : ""}</div>`
                        : ""
                    }
                    <div style="display:flex; gap:6px; align-items:center; margin-top:8px;">
                      <button class="chip-btn" id="dq-speak-ans">🔊 Озвучить</button>
                    </div>
                    `
                    : `
                    <div class="diff-tokens">${renderDiffTokens(checkedResult.diff)}</div>
                    <div class="explain-card">
                      <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap; margin-bottom:4px;">
                        <button class="chip-btn" id="dq-speak-ans">🔊 Озвучить</button>
                        <button class="chip-btn" id="dq-save-phrase" style="color:var(--accent); font-weight:700;">+ В словарь (SRS)</button>
                      </div>
                      ${
                        nativeSentence && nativeSentence !== checkedResult.matched_target
                          ? `<div style="font-size:13.5px; display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap;">
                              <span><strong>Как говорят носители:</strong> ${renderClickableWords(nativeSentence)}</span>
                              <button type="button" class="chip-btn" id="dq-speak-native" title="Озвучить вариант носителей">🔊</button>
                            </div>`
                          : ""
                      }
                      ${checkedResult.explanation_ru || item.explanation_ru ? `<div style="font-size:13px; color:var(--text-secondary);">${escapeHtml(checkedResult.explanation_ru || item.explanation_ru)}</div>` : ""}
                      ${
                        !checkedResult.is_correct && checkedResult.remediation
                          ? `<div style="margin-top:6px; padding:9px 11px; border-radius:11px; background:var(--orange-soft); border:1px solid rgba(255,149,0,0.3); display:flex; flex-direction:column; gap:7px;">
                              <div style="font-size:12.5px;">🎯 <strong>${escapeHtml(checkedResult.remediation.category)}:</strong> ${escapeHtml(checkedResult.remediation.tip)}</div>
                              <div style="display:flex; gap:6px; flex-wrap:wrap;">
                                ${
                                  checkedResult.remediation.practice_mode === "vocab"
                                    ? `<button type="button" class="chip-btn" id="dq-rem-vocab-unit" style="color:var(--accent); font-weight:700;">🃏 Слова главы (Quizlet)</button>
                                       <button type="button" class="chip-btn" id="dq-rem-oxford">📚 Колоды Oxford</button>`
                                    : `<button type="button" class="chip-btn" id="dq-rem-theory">📖 Теория (${escapeHtml(checkedResult.remediation.unit_label)})</button>
                                       <button type="button" class="chip-btn" id="dq-rem-drill" style="color:var(--accent); font-weight:700;">⚡ Закрепить эту тему</button>`
                                }
                              </div>
                            </div>`
                          : ""
                      }
                      <div style="font-size:11.5px; color:var(--text-tertiary);">💡 Нажмите на любое английское слово, чтобы добавить его в словарь.</div>
                    </div>
                    `
                }
              </div>
              `
              : ""
          }
        </div>
      </div>`;

    // Bindings
    root.querySelector("#dq-exit")?.addEventListener("click", () => navigate("dashboard"));
    root.querySelector("#dq-play-vocab")?.addEventListener("click", () => say(item.term));
    root.querySelector("#dq-play-normal")?.addEventListener("click", () => say(item.target_text, ttsRate));
    root.querySelector("#dq-play-slow")?.addEventListener("click", () => say(item.target_text, 0.75));
    root.querySelector("#dq-cant-listen")?.addEventListener("click", () => {
      skipAudioForSession = true;
      toast("Диктанты в этой сессии заменены на задания с пропусками");
      resetCard(false);
      draw();
    });

    root.querySelector("#dq-hint-btn")?.addEventListener("click", () => {
      showHint = !showHint;
      draw();
    });

    // Word builder tap + touch/mouse drag-and-drop
    if (tType === "builder") {
      attachWordBuilderDnD({
        root,
        zoneSelector: "#dq-selected-zone",
        poolSelector: "#dq-pool-zone",
        getSelected: () => selectedTiles,
        getPool: () => poolTiles,
        isLocked: () => Boolean(checkedResult),
        onChange: () => draw(),
      });
    }

    // Vocab 4-choice clicks
    root.querySelectorAll("[data-opt-idx]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (checkedResult) return;
        const oIdx = Number(btn.getAttribute("data-opt-idx"));
        chosenOptionIdx = oIdx;
        const chosen = item.options[oIdx];
        const isCorrect = Boolean(chosen?.is_correct);
        checkedResult = { is_correct: isCorrect, status: isCorrect ? "correct" : "incorrect" };
        sessionTotal++;
        if (isCorrect) {
          sessionCorrect++;
          combo++;
          sessionXp += 5;
        } else {
          combo = 0;
          sessionXp += 2;
          if (!isMistakeRound) mistakes.push(item);
        }
        try {
          await api.reviewVocab(item.vocab_id, isCorrect ? 3 : 1);
        } catch (_) {}
        if (settings.auto_play_audio !== "false") say(item.term);
        draw();
      });
    });

    // Exercise answer check
    const submitExercise = async (forceEmpty = false) => {
      if (checkedResult) return;
      let userAnswer = "";
      if (forceEmpty) userAnswer = "";
      else if (tType === "builder") userAnswer = selectedTiles.map((t) => t.w).join(" ").replace(/\s+([.,?!;:])/g, "$1");
      else userAnswer = root.querySelector("#dq-text-input")?.value?.trim() || "";
      draftText = userAnswer;

      const isCloze = tType === "cloze";
      const res = await api.checkAnswer({
        language_code: lang,
        exercise_id: item.id,
        error_id: item.error_id || null,
        mode: tType,
        prompt_ru: item.prompt_ru,
        target_text: isCloze ? currentCloze.answer : item.target_text,
        full_target_text: item.target_text,
        alternatives: isCloze ? [] : item.alternatives || [],
        user_answer: userAnswer,
        explanation_ru: item.explanation_ru,
        use_ai_check: !isCloze && hasGemini,
      });

      if (isCloze) {
        const used = usedClozeByItem.get(item.id) || new Set();
        used.add((currentCloze.answer || "").toLowerCase());
        usedClozeByItem.set(item.id, used);
      }

      checkedResult = res;
      sessionTotal++;
      if (res.is_correct) {
        sessionCorrect++;
        combo++;
        sessionXp += 8;
      } else {
        combo = 0;
        sessionXp += 2;
        if (!isMistakeRound) mistakes.push(item);
        if (res.remediation?.topic_id) {
          const prev = sessionRemediations.get(res.remediation.topic_id);
          sessionRemediations.set(res.remediation.topic_id, {
            ...res.remediation,
            count: (prev?.count || 0) + 1,
          });
        }
      }
      if (settings.auto_play_audio !== "false") say(item.target_text);
      draw();
    };

    root.querySelector("#dq-check-btn")?.addEventListener("click", () => submitExercise(false));
    root.querySelector("#dq-idk-btn")?.addEventListener("click", () => submitExercise(true));

    const inp = root.querySelector("#dq-text-input");
    if (inp && !checkedResult) {
      inp.focus();
      inp.addEventListener("input", () => { draftText = inp.value; });
      inp.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
          e.preventDefault();
          submitExercise(false);
        }
      });
    }

    // Post-check actions
    root.querySelector("#dq-rem-theory")?.addEventListener("click", () => {
      const rem = checkedResult?.remediation;
      if (rem?.topic_id) navigate("courses", { topicId: rem.topic_id, step: "theory" });
    });
    root.querySelector("#dq-rem-drill")?.addEventListener("click", () => {
      const rem = checkedResult?.remediation;
      if (rem?.topic_id) navigate("practice", { mode: "topic", topicId: rem.topic_id, practiceMode: rem.practice_mode || "cloze" });
    });
    root.querySelector("#dq-rem-vocab-unit")?.addEventListener("click", () => {
      const rem = checkedResult?.remediation;
      if (rem?.topic_id) navigate("courses", { topicId: rem.topic_id, step: "vocab" });
      else navigate("vocabulary");
    });
    root.querySelector("#dq-rem-oxford")?.addEventListener("click", () => navigate("vocabulary"));
    root.querySelector("#dq-speak-ans")?.addEventListener("click", () => say(tType === "vocab_choice" ? item.term : item.target_text));
    root.querySelector("#dq-speak-native")?.addEventListener("click", () => say(nativeSentence));
    root.querySelector("#dq-save-phrase")?.addEventListener("click", async () => {
      try {
        await api.addVocab({
          language_code: lang,
          term: nativeSentence,
          translation_ru: item.prompt_ru || "Конструкция из дневного квеста",
          topic_tag: item.topic_title || "Конструкции",
          example_target: item.target_text || nativeSentence,
          example_ru: item.prompt_ru || "",
        });
        toast("Конструкция добавлена в словарь (SRS)!");
      } catch (err) {
        toast(`Ошибка: ${err.message}`);
      }
    });

    root.querySelectorAll("[data-quick-word]").forEach((el) => {
      el.addEventListener("click", () => {
        const word = el.getAttribute("data-quick-word");
        openWordModal({
          term: word,
          topic_tag: item.topic_title || item.topic_tag || "Из практики",
          example_target: tType === "vocab_choice" ? item.example_target || item.term : nativeSentence,
        });
      });
    });

    const goNext = () => {
      idx++;
      resetCard(false);
      draw();
    };
    root.querySelector("#dq-next-btn")?.addEventListener("click", goNext);
    if (checkedResult) {
      root.querySelector("#dq-next-btn")?.focus();
    }
  }

  resetCard(false);
  draw();
}
