import { api } from "./api.js";
import { speakText, stopSpeaking } from "./speech.js";
import { syncWidgetToGist } from "./widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function normalizeAns(s = "") {
  return String(s)
    .toLowerCase()
    .replace(/[’'`]/g, "'")
    .replace(/[.,!?;:()\[\]"]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function levenshtein(a, b) {
  const m = a.length;
  const n = b.length;
  if (!m) return n;
  if (!n) return m;
  const dp = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
  for (let i = 0; i <= m; i++) dp[i][0] = i;
  for (let j = 0; j <= n; j++) dp[0][j] = j;
  for (let i = 1; i <= m; i++) {
    for (let j = 1; j <= n; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      dp[i][j] = Math.min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost);
    }
  }
  return dp[m][n];
}

function checkEnglishAnswer(userInput, targetTerm) {
  const u = normalizeAns(userInput);
  if (!u) return { ok: false, typo: false };
  const rawVariants = String(targetTerm || "")
    .split("/")
    .map((p) => normalizeAns(p.replace(/\([^)]*\)/g, "").replace(/\+\s*v-?ing|\+\s*v1/gi, "")))
    .filter(Boolean);
  const candidates = new Set();
  for (const v of rawVariants) {
    candidates.add(v);
    if (v.startsWith("to ")) candidates.add(v.slice(3).trim());
    if (v.startsWith("a ") || v.startsWith("an ")) candidates.add(v.replace(/^an?\s+/, "").trim());
    if (v.startsWith("be ")) candidates.add(v.slice(3).trim());
  }
  if (candidates.has(u)) return { ok: true, typo: false };
  for (const c of candidates) {
    if (c.length >= 5 && levenshtein(u, c) <= 1) return { ok: true, typo: true };
    if (c.length >= 10 && levenshtein(u, c) <= 2) return { ok: true, typo: true };
  }
  return { ok: false, typo: false };
}

function checkRussianAnswer(userInput, targetRu) {
  const u = normalizeAns(userInput);
  if (!u || u.length < 2) return { ok: false };
  const full = normalizeAns(targetRu);
  if (u === full) return { ok: true };
  const parts = String(targetRu || "")
    .split(/[,;()\/]+/)
    .map((p) => normalizeAns(p))
    .filter((p) => p.length >= 2);
  for (const p of parts) {
    if (u === p) return { ok: true };
    if (u.length >= 4 && p.length >= 4 && (p.includes(u) || u.includes(p))) return { ok: true };
    if (p.length >= 6 && levenshtein(u, p) <= 1) return { ok: true };
  }
  return { ok: false };
}

export function formatIntervalRu(days) {
  const d = Number(days || 0);
  if (d <= 0) return "сегодня";
  if (d === 1) return "через 1 день";
  if (d >= 2 && d <= 4) return `через ${d} дня`;
  if (d === 7) return "через 1 неделю (7 дн.)";
  if (d === 14) return "через 2 недели (14 дн.)";
  if (d === 30) return "через 1 месяц (30 дн.)";
  if (d === 60) return "через 2 месяца (60 дн.)";
  if (d === 120) return "через 4 месяца (120 дн.)";
  return `через ${d} дн.`;
}

export function predictNextCleanDays(prevInterval) {
  const p = Number(prevInterval || 0);
  if (p < 7) return 7;
  if (p < 14) return 14;
  if (p < 30) return 30;
  if (p < 60) return 60;
  if (p < 120) return 120;
  return Math.min(180, p + 60);
}

export function getWordStatusBadge(word) {
  const today = new Date().toISOString().slice(0, 10);
  const reps = Number(word.repetitions || 0);
  const intDays = Number(word.interval_days || 0);
  const nextDate = word.next_review_date || "";
  if (!word.last_reviewed_at && reps === 0 && intDays === 0) {
    return { cls: "pill", text: "Новое" };
  }
  if (nextDate && nextDate <= today) {
    return { cls: "pill orange", text: "⏰ Повторить сегодня" };
  }
  if (intDays >= 30) {
    return { cls: "pill green", text: `✓ ${formatIntervalRu(intDays)}` };
  }
  if (intDays >= 7) {
    return { cls: "pill blue", text: `✓ ${formatIntervalRu(intDays)}` };
  }
  return { cls: "pill orange", text: `🔁 ${formatIntervalRu(intDays)}` };
}

const MODE_LABELS = {
  learn: "📖 Сначала выучить → упр.",
  mix: "✨ Умный микс",
  cloze_ctx: "🧩 Вставка в фразу",
  mc_en_ru: "🇬🇧→🇷🇺 Выбор (EN→RU)",
  mc_ru_en: "🇷🇺→🇬🇧 Выбор (RU→EN)",
  write_en: "⌨️ Написать (RU→EN)",
  write_ru: "✍️ Перевод (EN→RU)",
  flashcard: "🃏 Карточки (Flip)",
};

const IRREGULAR_VERBS_SET = new Set([
  "be", "become", "begin", "break", "bring", "build", "buy", "catch", "choose", "come",
  "cost", "cut", "do", "draw", "drink", "drive", "eat", "fall", "feel", "find", "fly",
  "forget", "get", "give", "go", "grow", "have", "hear", "hold", "keep", "know", "lead",
  "leave", "lend", "let", "lose", "make", "mean", "meet", "pay", "put", "read", "rise",
  "run", "say", "see", "sell", "send", "set", "show", "shut", "sing", "sit", "sleep",
  "speak", "spend", "stand", "steal", "stick", "swim", "take", "teach", "tell", "think",
  "throw", "understand", "wake", "wear", "win", "write",
]);

const CVC_DOUBLE_VERBS = new Set([
  "stop", "plan", "drop", "skip", "step", "fit", "submit", "commit", "admit", "permit",
  "occur", "prefer", "refer", "control", "cancel", "travel", "equip", "regret", "transfer",
]);

function cleanVocabBase(rawTerm) {
  return String(rawTerm || "")
    .trim()
    .replace(/^to\s+/i, "")
    .replace(/\([^)]*\)/g, "")
    .replace(/\+\s*v-?ing|\+\s*v1/gi, "")
    .trim();
}

function inflectRegularEd(word) {
  const w = word.toLowerCase();
  if (!w || w.includes(" ") || IRREGULAR_VERBS_SET.has(w)) return null;
  if (CVC_DOUBLE_VERBS.has(w)) return `${w}${w[w.length - 1]}ed`;
  if (w.endsWith("e")) return `${w}d`;
  if (/[^aeiou]y$/.test(w)) return `${w.slice(0, -1)}ied`;
  return `${w}ed`;
}

function inflectIng(word) {
  const w = word.toLowerCase();
  if (!w || w.includes(" ")) return null;
  if (CVC_DOUBLE_VERBS.has(w)) return `${w}${w[w.length - 1]}ing`;
  if (w.endsWith("ie")) return `${w.slice(0, -2)}ying`;
  if (w.endsWith("e") && !/(ee|ye|oe)$/.test(w)) return `${w.slice(0, -1)}ing`;
  return `${w}ing`;
}

function inflectThirdOrPlural(word) {
  const w = word.toLowerCase();
  if (!w || w.includes(" ")) return null;
  if (w === "have") return "has";
  if (w === "be") return "is";
  if (/(s|x|z|ch|sh|o)$/.test(w)) return `${w}es`;
  if (/[^aeiou]y$/.test(w)) return `${w.slice(0, -1)}ies`;
  return `${w}s`;
}

function applyInflection(word, kind, capitalizeFirst = false) {
  let out = null;
  if (kind === "ed") out = inflectRegularEd(word);
  else if (kind === "ing") out = inflectIng(word);
  else if (kind === "s") out = inflectThirdOrPlural(word);
  if (!out) return null;
  if (capitalizeFirst) return out.charAt(0).toUpperCase() + out.slice(1);
  return out;
}

function detectInflectionKind(baseTerm, matched) {
  const b = (baseTerm || "").toLowerCase();
  const m = (matched || "").toLowerCase();
  if (!b || !m || b === m) return "exact";
  if (b.includes(" ")) return "other";
  if (inflectRegularEd(b) === m) return "ed";
  if (inflectIng(b) === m) return "ing";
  if (inflectThirdOrPlural(b) === m) return "s";
  return "other";
}

function buildContextCloze(word) {
  const ex = String(word.example_target || "").trim();
  const rawTerm = String(word.term || "").trim();
  if (!ex || !rawTerm) return null;
  const cleanTerm = cleanVocabBase(rawTerm);
  if (!cleanTerm) return null;
  const escaped = cleanTerm.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  // Match exact phrase or inflected single word (e.g. cover -> covers/covered/covering)
  const rx = cleanTerm.includes(" ")
    ? new RegExp(`\\b${escaped}\\b`, "i")
    : new RegExp(`\\b${escaped}(?:s|es|ed|d|ing|ies|ied)?\\b`, "i");
  const m = ex.match(rx);
  if (m) {
    const answer = m[0];
    const formKind = detectInflectionKind(cleanTerm, answer);
    return {
      sentence: ex.replace(rx, "___"),
      answer,
      baseTerm: cleanTerm,
      isInflected: answer.toLowerCase() !== cleanTerm.toLowerCase(),
      formKind,
    };
  }
  // Fallback stem match (e.g. study -> studied, analyze -> analyzed)
  if (!cleanTerm.includes(" ") && cleanTerm.length >= 5) {
    const stem = cleanTerm.slice(0, -1).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const rx2 = new RegExp(`\\b${stem}[a-z]{1,4}\\b`, "i");
    const m2 = ex.match(rx2);
    if (m2) {
      const answer = m2[0];
      const formKind = detectInflectionKind(cleanTerm, answer);
      return {
        sentence: ex.replace(rx2, "___"),
        answer,
        baseTerm: cleanTerm,
        isInflected: answer.toLowerCase() !== cleanTerm.toLowerCase(),
        formKind,
      };
    }
  }
  return null;
}

/**
 * Mounts an interactive Quizlet-style Vocabulary Learning Studio inside a container element.
 * Supports:
 * - mix (cycles EN->RU MC, RU->EN MC, Write EN by RU, Translate EN->RU)
 * - mc_en_ru, mc_ru_en, write_en, write_ru, flashcard
 * - Adaptive 7 -> 14 -> 30 -> 60 -> 120 day SRS (shrinks on mistakes + re-queues in session)
 */
export function mountUnitQuizlet(container, opts) {
  const {
    words = [],
    lang = "en",
    settings = {},
    initialMode = "mix",
    sessionSize = 0,
    onWordUpdated = null,
    onExit = null,
    onStatsChanged = null,
    toast = () => {},
  } = opts;

  if (!words.length) {
    container.innerHTML = `<div class="card empty-card"><p>В этой главе пока нет слов для тренировки.</p></div>`;
    return () => {};
  }

  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  const ttsVoice = lang === "de" ? (settings.tts_voice_de || "") : (settings.tts_voice_en || "");
  const ttsRate = Number(settings.tts_rate || 1.0);
  const say = (txt, rate = ttsRate) => speakText(txt, { lang: ttsLang, rate, voiceName: ttsVoice });

  const MIX_CYCLE = ["mc_en_ru", "cloze_ctx", "mc_ru_en", "write_en", "write_ru"];

  let sessionMode = initialMode || "mix";
  let studyPhase = "quiz"; // 'intro' | 'quiz' (used in 'learn' guided mode)
  let introBatch = [];
  let introIdx = 0;
  let introKept = [];
  let queue = [];
  let idx = 0;
  let answered = null; // { isCorrect, typo, chosen, userText, nextDays, shrunk, message }
  let flipped = false;
  let showHint = false;
  let mistakeIds = new Set();
  let resultsByWord = new Map(); // word.id -> { word, clean, interval_days, next_review_date }
  let totalAnswered = 0;
  let cleanFirstTry = 0;

  function sortPrioritizedWords() {
    const today = new Date().toISOString().slice(0, 10);
    return [...words].sort((a, b) => {
      const aDue = !a.last_reviewed_at || (a.next_review_date || "") <= today ? 0 : 1;
      const bDue = !b.last_reviewed_at || (b.next_review_date || "") <= today ? 0 : 1;
      if (aDue !== bDue) return aDue - bDue;
      return (a.interval_days || 0) - (b.interval_days || 0) || (Math.random() - 0.5);
    });
  }

  function resolveTaskType(word, rawType) {
    if (rawType === "cloze_ctx" && !buildContextCloze(word)) {
      return "mc_ru_en";
    }
    return rawType;
  }

  function buildQueue(modeKey, customWords = null) {
    const sorted = customWords ? [...customWords] : sortPrioritizedWords();
    const picked = !customWords && sessionSize > 0 && sorted.length > sessionSize ? sorted.slice(0, sessionSize) : sorted;
    if (modeKey === "learn") {
      // Phase 2 of Learn-Then-Practice: 2 progressive exercises per learned word!
      // Round 1: Context Cloze (or EN->RU choice), Round 2: Active Spelling / RU->EN recall
      const pass1 = picked.map((w, i) => ({
        word: w,
        taskType: resolveTaskType(w, i % 2 === 0 ? "cloze_ctx" : "mc_en_ru"),
        isRetry: false,
        options: null,
      }));
      const pass2 = shuffle(picked).map((w, i) => ({
        word: w,
        taskType: i % 2 === 0 ? "write_en" : "mc_ru_en",
        isRetry: false,
        options: null,
      }));
      return [...pass1, ...pass2];
    }
    return picked.map((w, i) => ({
      word: w,
      taskType: resolveTaskType(w, modeKey === "mix" ? MIX_CYCLE[i % MIX_CYCLE.length] : modeKey),
      isRetry: false,
      options: null,
    }));
  }

  function ensureOptions(entry) {
    if (entry.options) return entry.options;
    const isEnToRu = entry.taskType === "mc_en_ru";

    if (entry.taskType === "cloze_ctx") {
      const ctx = entry.ctxCloze || buildContextCloze(entry.word);
      entry.ctxCloze = ctx;
      const targetPos = String(entry.word.part_of_speech || "").toLowerCase();
      const capFirst = Boolean(ctx?.answer && /^[A-Z]/.test(ctx.answer));

      // Try to inflect all 4 options into the exact grammatical form needed in the blank
      if (ctx && ctx.isInflected && ["ed", "ing", "s"].includes(ctx.formKind)) {
        const inflectablePool = shuffle(
          words.filter((w) => {
            if (w.id === entry.word.id) return false;
            const pos = String(w.part_of_speech || "").toLowerCase();
            if (targetPos && pos !== targetPos) return false;
            const base = cleanVocabBase(w.term);
            if (!base || base.includes(" ")) return false;
            return Boolean(applyInflection(base, ctx.formKind, capFirst));
          })
        );
        if (inflectablePool.length >= 3) {
          const picked = inflectablePool.slice(0, 3);
          const pool = shuffle([
            { id: entry.word.id, label: ctx.answer, isCorrect: true },
            ...picked.map((w) => ({
              id: w.id,
              label: applyInflection(cleanVocabBase(w.term), ctx.formKind, capFirst),
              isCorrect: false,
            })),
          ]);
          entry.clozeUsesBaseForm = false;
          entry.options = pool;
          return entry.options;
        }
      }

      // Fallback: keep dictionary forms for all 4 options (preferring same POS) and display a clear note when inflected
      const samePos = shuffle(
        words.filter((w) => w.id !== entry.word.id && targetPos && String(w.part_of_speech || "").toLowerCase() === targetPos)
      );
      const otherPos = shuffle(
        words.filter((w) => w.id !== entry.word.id && (!targetPos || String(w.part_of_speech || "").toLowerCase() !== targetPos))
      );
      const others = [...samePos, ...otherPos].slice(0, 3);
      const pool = shuffle([entry.word, ...others]);
      entry.clozeUsesBaseForm = Boolean(ctx && ctx.isInflected);
      entry.options = pool.map((w) => ({
        id: w.id,
        label: w.term,
        isCorrect: w.id === entry.word.id,
      }));
      return entry.options;
    }

    const others = shuffle(words.filter((w) => w.id !== entry.word.id)).slice(0, 3);
    const pool = shuffle([entry.word, ...others]);
    entry.options = pool.map((w) => ({
      id: w.id,
      label: isEnToRu ? w.translation_ru : w.term,
      isCorrect: w.id === entry.word.id,
    }));
    return entry.options;
  }

  function startSession(modeKey = sessionMode) {
    stopSpeaking();
    sessionMode = modeKey;
    idx = 0;
    answered = null;
    flipped = false;
    showHint = false;
    mistakeIds = new Set();
    resultsByWord = new Map();
    totalAnswered = 0;
    cleanFirstTry = 0;

    if (sessionMode === "learn") {
      const sorted = sortPrioritizedWords();
      introBatch = sorted.slice(0, Math.min(6, sorted.length));
      introIdx = 0;
      introKept = [];
      studyPhase = "intro";
      queue = [];
      draw();
      if (introBatch[0] && settings.auto_play_audio !== "0") {
        setTimeout(() => say(introBatch[0].term), 180);
      }
      return;
    }

    studyPhase = "quiz";
    queue = buildQueue(sessionMode);
    draw();
  }

  async function recordWordOutcome(entry, isCorrect, { qualityOverride = null, typo = false, userText = "", chosen = null } = {}) {
    const w = entry.word;
    const hadPriorMistake = mistakeIds.has(w.id);
    let quality;
    if (qualityOverride !== null) {
      quality = qualityOverride;
    } else if (!isCorrect) {
      quality = 1;
      mistakeIds.add(w.id);
    } else if (hadPriorMistake || entry.isRetry) {
      quality = 2; // Recovered after a mistake -> keep short interval, do not jump to 7/14/30d!
    } else {
      quality = 4; // Zero errors -> full 7 -> 14 -> 30 -> 60 -> 120d ladder!
    }

    totalAnswered += 1;
    if (isCorrect && !hadPriorMistake && !entry.isRetry) {
      cleanFirstTry += 1;
    }

    let updated = w;
    try {
      const res = await api.reviewVocab(w.id, quality);
      if (res?.item) {
        updated = res.item;
        Object.assign(w, res.item);
        if (onWordUpdated) onWordUpdated(res.item);
      }
      if (onStatsChanged) onStatsChanged();
      syncWidgetToGist(lang).catch(() => {});
    } catch (_) {}

    const nextDays = Number(updated.interval_days || (isCorrect ? 7 : 1));
    resultsByWord.set(w.id, {
      word: w,
      clean: isCorrect && !mistakeIds.has(w.id),
      interval_days: nextDays,
      next_review_date: updated.next_review_date || "",
    });

    if (!isCorrect) {
      // Re-queue this word near the end of the session (preferring active write or RU->EN recall)
      const retryType = entry.taskType === "mc_en_ru" ? "mc_ru_en" : "write_en";
      queue.push({ word: w, taskType: retryType, isRetry: true, options: null });
    }

    const msg = !isCorrect
      ? `Была ошибка — интервал сокращён (${formatIntervalRu(nextDays)}), и слово вернётся в конец серии!`
      : hadPriorMistake || entry.isRetry
      ? `Исправлено! Так как была ошибка, закрепим слово ${formatIntervalRu(nextDays)}.`
      : typo
      ? `Почти идеально (мелкая опечатка)! Следующее повторение — ${formatIntervalRu(nextDays)}.`
      : `Без ошибок! Следующее повторение — ${formatIntervalRu(nextDays)}.`;

    answered = {
      isCorrect,
      typo,
      chosen,
      userText,
      nextDays,
      shrunk: !isCorrect,
      message: msg,
    };

    if (settings.auto_play_audio !== "0") {
      say(w.term);
    }
    draw();
  }

  function advance() {
    stopSpeaking();
    idx += 1;
    answered = null;
    flipped = false;
    showHint = false;
    draw();
  }

  const keyHandler = (e) => {
    if (!document.body.contains(container)) {
      window.removeEventListener("keydown", keyHandler);
      return;
    }
    const entry = queue[idx];
    if (!entry) return;
    const isInputFocused = ["INPUT", "TEXTAREA"].includes(document.activeElement?.tagName || "");

    if (e.key === "Enter" && answered) {
      e.preventDefault();
      advance();
      return;
    }
    if (!answered && (entry.taskType === "mc_en_ru" || entry.taskType === "mc_ru_en" || entry.taskType === "cloze_ctx") && !isInputFocused) {
      const num = Number(e.key);
      if (num >= 1 && num <= 4) {
        const btn = container.querySelector(`[data-qz-opt="${num - 1}"]`);
        if (btn) btn.click();
      }
    }
    if (!answered && entry.taskType === "flashcard" && e.code === "Space" && !isInputFocused) {
      e.preventDefault();
      flipped = !flipped;
      draw();
    }
  };
  window.addEventListener("keydown", keyHandler);

  function draw() {
    // PHASE 1 OF GUIDED LEARN MODE: Introduce 6 words with audio & example BEFORE exercises!
    if (studyPhase === "intro") {
      const w = introBatch[introIdx];
      if (!w) {
        // Transition to Phase 2: Active Exercises on the words Pavel just studied!
        if (!introKept.length) {
          toast("Все 6 слов отмечены как «Уже знаю»! Подбираем следующую порцию...");
          startSession("learn");
          return;
        }
        studyPhase = "quiz";
        queue = buildQueue("learn", introKept);
        idx = 0;
        toast(`⚡ Отлично! Теперь закрепим эти ${introKept.length} слов в упражнениях!`);
        draw();
        return;
      }

      const introPct = Math.round((introIdx / Math.max(1, introBatch.length)) * 100);
      container.innerHTML = `
        <div class="card qz-card">
          <div class="qz-topbar">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
              ${onExit ? `<button type="button" class="btn ghost sm" id="qz-exit-top" style="padding-left:0;">← К списку слов</button>` : ""}
              <span class="pill indigo">📖 Этап 1 из 2 · Знакомство со словами</span>
            </div>
            <span style="font-size:13px; font-weight:800; color:var(--text-secondary);">Слово ${introIdx + 1} / ${introBatch.length}</span>
          </div>

          <div class="progress-track" style="margin-bottom:14px;">
            <div class="progress-fill" style="width:${Math.max(8, introPct)}%;"></div>
          </div>

          <div class="qz-prompt-block" style="padding:24px 16px;">
            <div style="display:flex; justify-content:center; gap:6px; margin-bottom:8px; flex-wrap:wrap;">
              ${w.part_of_speech ? `<span class="pill">${escapeHtml(w.part_of_speech)}</span>` : ""}
              ${w.level ? `<span class="pill purple">${escapeHtml(w.level)}</span>` : ""}
            </div>
            <div class="qz-prompt-main">${escapeHtml(w.term)}</div>
            <div style="font-size:19px; font-weight:700; color:var(--accent); margin-top:8px;">${escapeHtml(w.translation_ru)}</div>
            <div style="display:flex; gap:8px; justify-content:center; margin-top:12px;">
              <button type="button" class="chip-btn" id="qz-intro-say">🔊 Произнести</button>
              <button type="button" class="chip-btn" id="qz-intro-slow">🐢 0.75x</button>
            </div>
            ${
              w.example_target
                ? `<div style="margin-top:16px; padding:12px 14px; border-radius:14px; background:var(--bg-elevated); border:1px solid var(--border-hairline); text-align:left;">
                    <div style="font-size:11.5px; color:var(--text-tertiary); font-weight:700; text-transform:uppercase; margin-bottom:4px;">Живой пример в предложении:</div>
                    <div style="font-size:14.5px; font-weight:600; line-height:1.45;">«${escapeHtml(w.example_target)}»</div>
                    ${w.example_ru ? `<div style="font-size:13px; color:var(--text-secondary); margin-top:4px;">${escapeHtml(w.example_ru)}</div>` : ""}
                  </div>`
                : ""
            }
          </div>

          <div style="display:flex; flex-direction:column; gap:9px;">
            <button type="button" class="btn primary lg" id="qz-intro-keep" style="width:100%; justify-content:center;">
              ${introIdx + 1 < introBatch.length ? "→ Запомнить и следующее слово" : `⚡ Перейти к упражнениям (${introKept.length + 1} слов) →`}
            </button>
            <button type="button" class="btn secondary" id="qz-intro-skip" style="width:100%; justify-content:center; color:var(--green);">
              ✓ Уже знаю это слово (пропустить на 60 дн.)
            </button>
          </div>
        </div>`;

      container.querySelector("#qz-exit-top")?.addEventListener("click", () => {
        window.removeEventListener("keydown", keyHandler);
        stopSpeaking();
        onExit();
      });
      container.querySelector("#qz-intro-say")?.addEventListener("click", () => say(w.term));
      container.querySelector("#qz-intro-slow")?.addEventListener("click", () => say(w.term, 0.75));
      container.querySelector("#qz-intro-keep")?.addEventListener("click", () => {
        introKept.push(w);
        introIdx += 1;
        draw();
        if (studyPhase === "intro" && introBatch[introIdx] && settings.auto_play_audio !== "0") {
          setTimeout(() => say(introBatch[introIdx].term), 160);
        }
      });
      container.querySelector("#qz-intro-skip")?.addEventListener("click", async () => {
        try {
          const res = await api.reviewVocab(w.id, 5);
          if (res?.item) {
            Object.assign(w, res.item);
            if (onWordUpdated) onWordUpdated(res.item);
          }
          if (onStatsChanged) onStatsChanged();
          syncWidgetToGist(lang).catch(() => {});
          toast(`✓ «${w.term}» пропущено (60 дн.)`);
        } catch (_) {}
        introIdx += 1;
        draw();
        if (studyPhase === "intro" && introBatch[introIdx] && settings.auto_play_audio !== "0") {
          setTimeout(() => say(introBatch[introIdx].term), 160);
        }
      });
      return;
    }

    if (idx >= queue.length) {
      // Session Complete Summary
      const summaryRows = Array.from(resultsByWord.values());
      const cleanCnt = summaryRows.filter((r) => r.clean).length;
      const acc = totalAnswered ? Math.round((cleanFirstTry / Math.max(1, summaryRows.length)) * 100) : 100;

      container.innerHTML = `
        <div class="card qz-card" style="text-align:center;">
          <div style="font-size:44px; margin-bottom:6px;">${cleanCnt === summaryRows.length ? "🏆" : "🎯"}</div>
          <div style="display:flex; justify-content:center; gap:7px; flex-wrap:wrap; margin-bottom:10px;">
            <span class="pill green">Без ошибок: ${cleanCnt} / ${summaryRows.length}</span>
            <span class="pill blue">С 1-го раза: ${Math.min(100, acc)}%</span>
          </div>
          <h3 style="margin:0 0 6px; font-size:21px; letter-spacing:-0.02em;">Серия Quizlet завершена!</h3>
          <p style="margin:0 0 16px; font-size:13.5px; color:var(--text-secondary);">
            Слова без ошибок автоматически ушли на интервал <strong>7 → 14 → 30 → 60 дней</strong>, а слова с ошибками вернутся раньше для закрепления.
          </p>

          <div class="qz-summary-list">
            ${summaryRows
              .map(
                (r) => `
              <div class="qz-summary-row">
                <div style="text-align:left;">
                  <strong>${escapeHtml(r.word.term)}</strong>
                  <span style="color:var(--text-secondary); font-size:12.5px; margin-left:6px;">— ${escapeHtml(r.word.translation_ru)}</span>
                </div>
                <span class="pill ${r.clean ? "green" : "orange"}">${r.clean ? "✓ " : "🔁 "}${formatIntervalRu(r.interval_days)}</span>
              </div>`
              )
              .join("")}
          </div>

          <div style="display:flex; justify-content:center; gap:8px; flex-wrap:wrap; margin-top:18px;">
            <button type="button" class="btn primary" id="qz-restart-mix">🔁 Ещё круг (Умный микс)</button>
            <button type="button" class="btn secondary" id="qz-restart-write">⌨️ Только написание (RU → EN)</button>
            ${onExit ? `<button type="button" class="btn ghost" id="qz-exit-btn">← К списку слов главы</button>` : ""}
          </div>
        </div>`;

      container.querySelector("#qz-restart-mix")?.addEventListener("click", () => startSession("mix"));
      container.querySelector("#qz-restart-write")?.addEventListener("click", () => startSession("write_en"));
      container.querySelector("#qz-exit-btn")?.addEventListener("click", () => {
        window.removeEventListener("keydown", keyHandler);
        onExit();
      });
      return;
    }

    const entry = queue[idx];
    const w = entry.word;
    const pct = Math.round((idx / Math.max(1, queue.length)) * 100);
    const nextCleanDays = predictNextCleanDays(w.interval_days);
    const taskBadgeMap = {
      cloze_ctx: { text: "🧩 Вставь слово в предложение", cls: "green" },
      mc_en_ru: { text: "🇬🇧→🇷🇺 Выбери перевод", cls: "blue" },
      mc_ru_en: { text: "🇷🇺→🇬🇧 Выбери слово", cls: "indigo" },
      write_en: { text: "⌨️ Напиши слово (RU → EN)", cls: "purple" },
      write_ru: { text: "✍️ Переведи на русский (EN → RU)", cls: "orange" },
      flashcard: { text: "🃏 Карточка (Flip)", cls: "green" },
    };
    const badge = taskBadgeMap[entry.taskType] || taskBadgeMap.mc_en_ru;

    let bodyHtml = "";

    if (entry.taskType === "cloze_ctx") {
      const ctxCloze = entry.ctxCloze || buildContextCloze(w) || { sentence: `___ (${w.translation_ru})`, answer: w.term, isInflected: false };
      entry.ctxCloze = ctxCloze;
      const optsList = ensureOptions(entry);
      bodyHtml = `
        <div class="qz-prompt-block">
          <div style="font-size:12px; font-weight:700; color:var(--text-tertiary); text-transform:uppercase; margin-bottom:6px;">
            ${entry.clozeUsesBaseForm ? "Подбери нужное слово по смыслу (в вариантах — начальная форма):" : "Подбери нужное слово в контексте:"}
          </div>
          <div class="qz-prompt-main" style="font-size:20px; line-height:1.4;">${escapeHtml(ctxCloze.sentence)}</div>
          ${w.example_ru ? `<div class="qz-example-sub">Перевод: ${escapeHtml(w.example_ru)}</div>` : `<div class="qz-example-sub">Подсказка: ${escapeHtml(w.translation_ru)}</div>`}
          ${
            entry.clozeUsesBaseForm
              ? `<div style="margin-top:8px; padding:6px 10px; border-radius:10px; background:var(--orange-soft); font-size:12px; color:var(--text-primary); line-height:1.35;">
                  ℹ️ Варианты указаны в <strong>начальной (словарной) форме</strong> — в предложении форма слова может отличаться (прошедшее время, <code>-s</code>, <code>-ing</code> и т.д.).
                </div>`
              : ""
          }
        </div>
        <div class="qz-choice-grid">
          ${optsList
            .map((o, oIdx) => {
              let cls = "dq-choice-btn";
              if (answered) {
                if (o.isCorrect) cls += " correct";
                else if (answered.chosen === oIdx) cls += " wrong";
              }
              return `
                <button type="button" class="${cls}" data-qz-opt="${oIdx}" ${answered ? "disabled" : ""}>
                  <span class="dq-choice-num">${oIdx + 1}</span>
                  <span>${escapeHtml(o.label)}</span>
                </button>`;
            })
            .join("")}
        </div>`;
    } else if (entry.taskType === "mc_en_ru" || entry.taskType === "mc_ru_en") {
      const optsList = ensureOptions(entry);
      const isEnToRu = entry.taskType === "mc_en_ru";
      bodyHtml = `
        <div class="qz-prompt-block">
          <div class="qz-prompt-main">${escapeHtml(isEnToRu ? w.term : w.translation_ru)}</div>
          ${isEnToRu ? `<button type="button" class="chip-btn" id="qz-say-btn" style="margin-top:8px;">🔊 Произнести</button>` : ""}
          ${isEnToRu && w.example_target ? `<div class="qz-example-sub">«${escapeHtml(w.example_target)}»</div>` : ""}
        </div>
        <div class="qz-choice-grid">
          ${optsList
            .map((o, oIdx) => {
              let cls = "dq-choice-btn";
              if (answered) {
                if (o.isCorrect) cls += " correct";
                else if (answered.chosen === oIdx) cls += " wrong";
              }
              return `
                <button type="button" class="${cls}" data-qz-opt="${oIdx}" ${answered ? "disabled" : ""}>
                  <span class="dq-choice-num">${oIdx + 1}</span>
                  <span>${escapeHtml(o.label)}</span>
                </button>`;
            })
            .join("")}
        </div>`;
    } else if (entry.taskType === "write_en" || entry.taskType === "write_ru") {
      const isWriteEn = entry.taskType === "write_en";
      const targetStr = isWriteEn ? w.term : w.translation_ru;
      const hintPreview = isWriteEn
        ? `${targetStr.slice(0, Math.min(2, targetStr.length))}${"•".repeat(Math.max(1, targetStr.length - 2))} (${targetStr.length} симв.)${w.example_ru ? ` · Контекст: ${w.example_ru}` : ""}`
        : `${targetStr.slice(0, Math.min(3, targetStr.length))}…${w.example_target ? ` · Пример: ${w.example_target}` : ""}`;

      bodyHtml = `
        <div class="qz-prompt-block">
          <div class="qz-prompt-main">${escapeHtml(isWriteEn ? w.translation_ru : w.term)}</div>
          ${!isWriteEn ? `<button type="button" class="chip-btn" id="qz-say-btn" style="margin-top:8px;">🔊 Произнести</button>` : ""}
          ${!isWriteEn && w.example_target ? `<div class="qz-example-sub">«${escapeHtml(w.example_target)}»</div>` : ""}
          ${isWriteEn && w.part_of_speech ? `<div class="qz-example-sub">${escapeHtml(w.part_of_speech)} · ${escapeHtml(w.level || "")}</div>` : ""}
        </div>

        <form id="qz-write-form" style="margin-top:14px;">
          <input type="text" class="qz-write-input" id="qz-write-input" autocomplete="off" autocorrect="off" autocapitalize="none" spellcheck="false"
            value="${escapeHtml(answered?.userText || "")}"
            placeholder="${isWriteEn ? (lang === "de" ? "Напиши слово по-немецки..." : "Напиши слово/фразу по-английски...") : "Напиши перевод по-русски..."}"
            ${answered ? "readonly" : ""} />
          ${
            showHint && !answered
              ? `<div style="margin-top:8px; padding:8px 11px; border-radius:10px; background:var(--orange-soft); font-size:12.5px;">💡 Подсказка: <strong>${escapeHtml(hintPreview)}</strong></div>`
              : ""
          }
          ${
            !answered
              ? `<div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-top:12px;">
                  <div style="display:flex; gap:6px; flex-wrap:wrap;">
                    <button type="button" class="btn ghost sm" id="qz-hint-btn">💡 Подсказка</button>
                    <button type="button" class="btn ghost sm" id="qz-idk-btn">Не помню</button>
                  </div>
                  <button type="submit" class="btn primary">Проверить ↵</button>
                </div>`
              : ""
          }
        </form>`;
    } else {
      // Flashcard Flip mode
      bodyHtml = `
        <div class="qz-flashcard ${flipped ? "flipped" : ""}" id="qz-flip-box" role="button" tabindex="0">
          ${
            !flipped
              ? `<div class="qz-prompt-main">${escapeHtml(w.term)}</div>
                 <div style="display:flex; gap:8px; justify-content:center; margin-top:10px;">
                   <button type="button" class="chip-btn" id="qz-say-btn">🔊 Произнести</button>
                 </div>
                 <div style="font-size:12.5px; color:var(--text-tertiary); margin-top:14px;">Нажми на карточку, чтобы увидеть перевод</div>`
              : `<div class="qz-prompt-main" style="color:var(--accent);">${escapeHtml(w.translation_ru)}</div>
                 <div style="font-size:16px; font-weight:700; margin-top:6px;">${escapeHtml(w.term)}</div>
                 ${w.example_target ? `<div class="qz-example-sub" style="margin-top:8px;">«${escapeHtml(w.example_target)}»<br/><span style="opacity:0.8;">${escapeHtml(w.example_ru || "")}</span></div>` : ""}
                 <div style="margin-top:10px;"><button type="button" class="chip-btn" id="qz-say-btn">🔊 Произнести</button></div>`
          }
        </div>
        ${
          flipped && !answered
            ? `<div class="qz-rate-grid">
                <button type="button" class="btn danger sm" data-qz-rate="1">❌ Не помнил<br/><small>Сократить (1–2 дн.)</small></button>
                <button type="button" class="btn secondary sm" data-qz-rate="2">🟠 Трудно<br/><small>Через 2–4 дн.</small></button>
                <button type="button" class="btn primary sm" data-qz-rate="4">✅ Знаю точно!<br/><small>Через ${nextCleanDays} дн.</small></button>
              </div>`
            : ""
        }`;
    }

    container.innerHTML = `
      <div class="card qz-card">
        <div class="qz-topbar">
          <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
            ${onExit ? `<button type="button" class="btn ghost sm" id="qz-exit-top" style="padding-left:0;">← К списку слов</button>` : ""}
            <span class="pill ${badge.cls}">${badge.text}</span>
            ${entry.isRetry ? `<span class="pill orange">🔁 Закрепление ошибки</span>` : ""}
          </div>
          <div style="display:flex; align-items:center; gap:8px;">
            ${!answered ? `<button type="button" class="chip-btn" id="qz-skip-known-btn" title="Отметить как уже знакомое слово (не показывать 60 дней)" style="color:var(--green); font-weight:700;">✓ Уже знаю</button>` : ""}
            <span style="font-size:13px; font-weight:800; color:var(--text-secondary); font-variant-numeric:tabular-nums;">${idx + 1} / ${queue.length}</span>
          </div>
        </div>

        <div class="progress-track" style="margin-bottom:12px;">
          <div class="progress-fill green" style="width:${pct}%;"></div>
        </div>

        <div class="qz-mode-strip">
          ${Object.entries(MODE_LABELS)
            .map(([k, lbl]) => `<button type="button" class="chip-btn ${sessionMode === k ? "active-chip" : ""}" data-qz-mode="${k}">${lbl}</button>`)
            .join("")}
        </div>

        ${bodyHtml}

        ${
          answered
            ? `<div class="qz-feedback ${answered.isCorrect ? "ok" : "err"}">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:8px;">
                  <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
                    <strong>${answered.isCorrect ? "✅ Верно!" : "❌ Ошибка"}</strong>
                    <span class="pill ${answered.isCorrect ? "green" : "orange"}">SRS: ${formatIntervalRu(answered.nextDays)}</span>
                  </div>
                  <button type="button" class="btn primary" id="qz-next-btn" style="flex-shrink:0;">Далее →</button>
                </div>
                <div style="font-size:14.5px; margin-bottom:4px;">
                  <strong>${escapeHtml(w.term)}</strong>${
                    entry.taskType === "cloze_ctx" && entry.ctxCloze?.isInflected
                      ? ` <span style="font-size:12.5px; color:var(--text-secondary);">(в предложении: <strong>${escapeHtml(entry.ctxCloze.answer)}</strong>)</span>`
                      : ""
                  } — ${escapeHtml(w.translation_ru)}
                </div>
                ${w.example_target ? `<div style="font-size:12.5px; color:var(--text-secondary); margin-bottom:6px;">${escapeHtml(w.example_target)}${w.example_ru ? ` — ${escapeHtml(w.example_ru)}` : ""}</div>` : ""}
                <div style="font-size:12.5px; color:var(--text-secondary); margin-bottom:8px;">${escapeHtml(answered.message)}</div>
                <div style="display:flex; gap:6px; flex-wrap:wrap;">
                  <button type="button" class="chip-btn" id="qz-say-fb">🔊 Озвучить</button>
                  ${
                    !answered.isCorrect && entry.taskType === "write_ru"
                      ? `<button type="button" class="chip-btn" id="qz-override-ok">✓ Засчитать (мой синоним)</button>`
                      : ""
                  }
                </div>
              </div>`
            : ""
        }
      </div>`;

    // Bindings
    container.querySelector("#qz-exit-top")?.addEventListener("click", () => {
      window.removeEventListener("keydown", keyHandler);
      stopSpeaking();
      onExit();
    });
    container.querySelector("#qz-skip-known-btn")?.addEventListener("click", async () => {
      if (answered) return;
      try {
        const res = await api.reviewVocab(w.id, 5);
        if (res?.item) {
          Object.assign(w, res.item);
          if (onWordUpdated) onWordUpdated(res.item);
          resultsByWord.set(w.id, {
            word: w,
            clean: true,
            interval_days: res.item.interval_days || 60,
            next_review_date: res.item.next_review_date || "",
          });
        }
        if (onStatsChanged) onStatsChanged();
        syncWidgetToGist(lang).catch(() => {});
        toast(`✓ «${w.term}» пропущено (повторим через 60 дн.)`);
      } catch (_) {}
      advance();
    });
    container.querySelectorAll("[data-qz-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextM = btn.getAttribute("data-qz-mode");
        if (nextM && nextM !== sessionMode) startSession(nextM);
      });
    });
    container.querySelector("#qz-say-btn")?.addEventListener("click", (e) => {
      e.stopPropagation();
      say(w.term);
    });
    container.querySelector("#qz-say-fb")?.addEventListener("click", () => say(w.term));

    // Multiple Choice
    container.querySelectorAll("[data-qz-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (answered) return;
        const oIdx = Number(btn.getAttribute("data-qz-opt"));
        const chosenOpt = entry.options[oIdx];
        recordWordOutcome(entry, Boolean(chosenOpt?.isCorrect), { chosen: oIdx });
      });
    });

    // Write Mode
    const writeInput = container.querySelector("#qz-write-input");
    if (writeInput && !answered) {
      setTimeout(() => writeInput.focus(), 40);
    }
    container.querySelector("#qz-hint-btn")?.addEventListener("click", () => {
      showHint = true;
      draw();
    });
    container.querySelector("#qz-idk-btn")?.addEventListener("click", () => {
      recordWordOutcome(entry, false, { userText: "" });
    });
    container.querySelector("#qz-write-form")?.addEventListener("submit", (e) => {
      e.preventDefault();
      if (answered) return;
      const val = (writeInput?.value || "").trim();
      if (!val) {
        toast("Введите слово или нажмите «Не помню»");
        writeInput?.focus();
        return;
      }
      if (entry.taskType === "write_en") {
        const res = checkEnglishAnswer(val, w.term);
        recordWordOutcome(entry, res.ok, { typo: res.typo, userText: val });
      } else {
        const res = checkRussianAnswer(val, w.translation_ru);
        recordWordOutcome(entry, res.ok, { userText: val });
      }
    });

    // Override synonym for RU translation
    container.querySelector("#qz-override-ok")?.addEventListener("click", async () => {
      // Remove the extra re-queued item we just appended and grant a clean pass
      if (queue.length > idx + 1 && queue[queue.length - 1].word.id === w.id && queue[queue.length - 1].isRetry) {
        queue.pop();
      }
      mistakeIds.delete(w.id);
      try {
        const res = await api.reviewVocab(w.id, 4);
        if (res?.item) {
          Object.assign(w, res.item);
          if (onWordUpdated) onWordUpdated(res.item);
          resultsByWord.set(w.id, {
            word: w,
            clean: true,
            interval_days: res.item.interval_days,
            next_review_date: res.item.next_review_date,
          });
          toast(`Засчитано! Повторение ${formatIntervalRu(res.item.interval_days)}`);
        }
      } catch (_) {}
      advance();
    });

    // Flashcard
    container.querySelector("#qz-flip-box")?.addEventListener("click", () => {
      if (answered) return;
      flipped = !flipped;
      draw();
    });
    container.querySelectorAll("[data-qz-rate]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const q = Number(btn.getAttribute("data-qz-rate"));
        recordWordOutcome(entry, q >= 3, { qualityOverride: q });
      });
    });

    container.querySelector("#qz-next-btn")?.addEventListener("click", advance);
  }

  startSession(sessionMode);
  return () => {
    window.removeEventListener("keydown", keyHandler);
    stopSpeaking();
  };
}
