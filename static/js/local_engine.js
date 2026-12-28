/**
 * 100% Browser-Native Local Engine for GitHub Pages / Standalone iPhone PWA.
 * Mirrors the Python backend API using localStorage + seed_data.json + direct Gemini REST API + PDF.js.
 * Works completely offline (except live Gemini calls) with zero server required!
 */

const STORAGE_KEY = "pavlingo_static_db_v1";

const EN_CONTRACTIONS = {
  "i'm": "i am", "you're": "you are", "he's": "he is", "she's": "she is", "it's": "it is",
  "we're": "we are", "they're": "they are", "i've": "i have", "you've": "you have",
  "we've": "we have", "they've": "they have", "i'll": "i will", "you'll": "you will",
  "he'll": "he will", "she'll": "she will", "we'll": "we will", "they'll": "they will",
  "i'd": "i would", "you'd": "you would", "he'd": "he would", "she'd": "she would",
  "we'd": "we would", "they'd": "they would", "don't": "do not", "doesn't": "does not",
  "didn't": "did not", "isn't": "is not", "aren't": "are not", "wasn't": "was not",
  "weren't": "were not", "haven't": "have not", "hasn't": "has not", "hadn't": "had not",
  "won't": "will not", "wouldn't": "would not", "can't": "cannot", "couldn't": "could not",
  "shouldn't": "should not", "mustn't": "must not", "let's": "let us",
  "there's": "there is", "that's": "that is", "what's": "what is",
};

const UK_US_MAP = {
  colour: "color", favour: "favor", behaviour: "behavior", neighbour: "neighbor",
  organise: "organize", optimise: "optimize", analyse: "analyze", generalise: "generalize",
  regularise: "regularize", minimise: "minimize", maximise: "maximize", centre: "center",
  programme: "program", modelling: "modeling", labelled: "labeled", travelling: "traveling",
};

const ARTICLES = new Set(["a", "an", "the", "der", "die", "das", "ein", "eine", "einen", "einem", "einer"]);
const PREPOSITIONS = new Set([
  "in", "on", "at", "to", "for", "with", "of", "by", "from", "about", "into", "over", "after",
  "under", "between", "through", "during", "without", "against", "upon", "within",
  "mit", "zu", "auf", "aus", "bei", "nach", "von", "vor", "über", "unter",
]);
const AUXILIARIES = new Set([
  "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
  "do", "does", "did", "will", "would", "shall", "should", "can", "could", "may", "might", "must",
  "bin", "bist", "ist", "sind", "habe", "hast", "hat", "haben", "werde", "wird",
]);

const COMMON_EN_PATTERNS = [
  [/\bi am agree\b/i, "I am agree", "I agree", "Времена", "«Agree» — обычный глагол, поэтому не нужен «am»."],
  [/\bdepend of\b/i, "depend of", "depend on", "Предлоги", "Правильное управление: depend ON something."],
  [/\binterested of\b/i, "interested of", "interested in", "Предлоги", "Правильный предлог: interested IN something."],
  [/\bexplain me\b/i, "explain me", "explain to me", "Предлоги", "После глагола explain нужен предлог TO: explain something to me."],
  [/\bdiscuss about\b/i, "discuss about", "discuss", "Предлоги", "Глагол discuss используется без предлога about."],
  [/\binformations\b/i, "informations", "information", "Лексика", "Information — неисчисляемое существительное (без -s)."],
  [/\badvices\b/i, "advices", "advice", "Лексика", "Advice — неисчисляемое существительное."],
  [/\bnever was in\b/i, "never was in", "have never been to", "Времена", "Для жизненного опыта используем Present Perfect: have never been to."],
];

const EN_ACADEMIC_CONNECTORS = [
  "however", "nevertheless", "nonetheless", "whereas", "although", "even though",
  "despite", "in spite of", "furthermore", "moreover", "in addition", "consequently",
  "therefore", "thus", "hence", "albeit", "provided that", "given that",
  "in terms of", "on the other hand", "on the one hand", "in contrast",
  "conversely", "specifically", "notably", "accordingly", "as a result", "in conclusion",
];
const DE_ACADEMIC_CONNECTORS = [
  "jedoch", "dennoch", "allerdings", "darüber hinaus", "außerdem",
  "im gegensatz dazu", "folglich", "deshalb", "daher", "obwohl", "während", "zusammenfassend",
];
const EN_HEDGING_WORDS = [
  "suggest", "suggests", "indicate", "indicates", "appear", "appears",
  "tend", "tends", "may", "might", "could", "potentially", "arguably", "likely", "primarily",
];
const INFORMAL_RULES = [
  [/\b(don't|doesn't|didn't|isn't|aren't|wasn't|weren't|can't|couldn't|won't|wouldn't|haven't|hasn't|it's|that's|there's|they're|we're|i'm)\b/gi,
    "Разговорное сокращение", "В академических текстах используйте полные формы (do not, is not, cannot, it is).", "Академический стиль"],
  [/\ba lot of\b|\blots of\b/gi, "«a lot of» — слишком разговорно", "Замените на: numerous, substantial, considerable, significant.", "Академический стиль"],
  [/\bvery good\b|\breally good\b/gi, "«very/really good» — разговорно", "Замените на: effective, robust, compelling, superior.", "Академический стиль"],
  [/\bstuff\b|\bthings\b/gi, "«stuff / things» — слишком расплывчато", "Уточните термин: factors, aspects, components, elements.", "Лексика"],
  [/\bin my opinion\b|\bi think\b/gi, "Слишком субъективно для научной работы", "Лучше: It can be argued that..., Evidence suggests that...", "Академический стиль"],
];

let seedCache = null;
let dbState = null;

function toLocalISO(d = new Date()) {
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}

function todayISO() {
  return toLocalISO(new Date());
}

function addDaysISO(days) {
  const d = new Date();
  d.setDate(d.getDate() + days);
  return toLocalISO(d);
}

function defaultSettings() {
  return {
    brand_name: "Pavlingo",
    brand_tagline: "Personal Language Studio",
    user_name: "Павел",
    widget_no_safari: "true",
    widget_show_art: "true",
    startup_srs_warmup: "true",
    theme: "system",
    active_language: "en",
    daily_goal_xp: "60",
    daily_goal_minutes: "15",
    daily_new_words_limit: "50",
    daily_quest_target: "30",
    goal_title: "Пройти весь учебник (A1 → C2 & JKU AI)",
    goal_target_level: "C2",
    goal_deadline: "",
    goal_target_hours: "80",
    goal_target_words: "642",
    goal_target_topics: "30",
    goal_target_drills: "1000",
    widget_gist_token: "",
    widget_gist_id: "",
    ai_provider: "gemini",
    gemini_api_key: "",
    gemini_model: "gemini-3.5-flash-lite",
    openai_api_key: "",
    openai_model: "gpt-4o-mini",
    ollama_url: "http://localhost:11434",
    ollama_model: "llama3.1",
    tts_accent_en: "en-US",
    tts_accent_de: "de-DE",
    tts_rate: "1.0",
    auto_play_audio: "true",
  };
}

async function ensureInit() {
  if (!seedCache) {
    const res = await fetch("./seed_data.json");
    if (!res.ok) throw new Error("Не удалось загрузить seed_data.json");
    seedCache = await res.json();
  }
  if (!dbState) {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      dbState = raw ? JSON.parse(raw) : null;
    } catch (_) {
      dbState = null;
    }
    if (!dbState) {
      dbState = {
        nextId: 1000,
        settings: defaultSettings(),
        custom_topics: [],
        custom_exercises: [],
        exercise_progress: {},
        vocabulary: seedCache.vocabulary.map((v, i) => ({
          id: i + 1,
          ...v,
          is_custom: 0,
          repetitions: 0,
          ease_factor: 2.5,
          interval_days: 0,
          next_review_date: todayISO(),
          last_reviewed_at: null,
        })),
        error_journal: [],
        daily_activity: {},
        chat_sessions: [],
        chat_messages: {},
        writing_submissions: [],
      };
      saveDB();
    } else {
      dbState.settings = { ...defaultSettings(), ...(dbState.settings || {}) };
      if (dbState.settings.gemini_model === "gemini-2.5-flash") {
        dbState.settings.gemini_model = "gemini-3.5-flash-lite";
      }
      dbState.writing_submissions = dbState.writing_submissions || [];
      // Auto-merge newly added seed vocabulary without overwriting user progress
      const existingKeys = new Set(
        (dbState.vocabulary || []).map((v) => `${v.language_code}:${v.term.toLowerCase()}`)
      );
      let merged = 0;
      for (const sv of seedCache.vocabulary || []) {
        const key = `${sv.language_code}:${sv.term.toLowerCase()}`;
        if (!existingKeys.has(key)) {
          dbState.vocabulary.push({
            id: nextId(),
            ...sv,
            is_custom: 0,
            repetitions: 0,
            ease_factor: 2.5,
            interval_days: 0,
            next_review_date: todayISO(),
            last_reviewed_at: null,
          });
          existingKeys.add(key);
          merged++;
        }
      }
      if (merged > 0) saveDB();

      // Auto-heal any error_journal rows previously logged with a single cloze word instead of the full sentence
      const exPoolAll = [...(seedCache.exercises || []), ...(dbState.custom_exercises || [])];
      const exById = new Map(exPoolAll.map((e) => [e.id, e]));
      const exByPrompt = new Map(exPoolAll.map((e) => [`${e.language_code}:${(e.prompt_ru || "").trim().toLowerCase()}`, e]));
      let healedErrors = 0;
      for (const er of dbState.error_journal || []) {
        const orig = exById.get(er.exercise_id) || exByPrompt.get(`${er.language_code}:${(er.prompt_ru || "").trim().toLowerCase()}`);
        if (orig && orig.target_text) {
          const curWords = (er.correct_answer || "").trim().split(/\s+/).filter(Boolean).length;
          const origWords = orig.target_text.trim().split(/\s+/).filter(Boolean).length;
          if (curWords <= 2 && origWords >= 4) {
            er.correct_answer = orig.target_text;
            er.exercise_id = orig.id;
            healedErrors++;
          }
        }
      }
      if (healedErrors > 0) saveDB();
    }
  }
  return dbState;
}

function saveDB() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(dbState));
  } catch (e) {
    console.warn("localStorage save failed:", e);
  }
}

function nextId() {
  dbState.nextId = (dbState.nextId || 1000) + 1;
  return dbState.nextId;
}

function allTopics(lang) {
  return [...seedCache.topics, ...(dbState.custom_topics || [])].filter((t) => t.language_code === lang);
}

function allExercises(lang) {
  return [...seedCache.exercises, ...(dbState.custom_exercises || [])].filter((e) => !lang || e.language_code === lang);
}

function recordActivity(lang, { xp = 0, drills = 0, words = 0, speaking = 0, minutes = 0 }) {
  const key = `${todayISO()}_${lang}`;
  const cur = dbState.daily_activity[key] || {
    activity_date: todayISO(), language_code: lang, xp: 0, drills_completed: 0, words_reviewed: 0, speaking_turns: 0, minutes_spent: 0,
  };
  cur.xp += xp;
  cur.drills_completed += drills;
  cur.words_reviewed += words;
  cur.speaking_turns += speaking;
  cur.minutes_spent = Math.round((cur.minutes_spent + minutes) * 10) / 10;
  dbState.daily_activity[key] = cur;
  saveDB();
}

function calcStreak(lang) {
  const activeDates = new Set(
    Object.values(dbState.daily_activity || {})
      .filter((a) => a.language_code === lang && (a.xp > 0 || a.drills_completed > 0 || a.words_reviewed > 0 || a.speaking_turns > 0))
      .map((a) => a.activity_date)
  );
  const cursor = new Date();
  if (!activeDates.has(toLocalISO(cursor))) {
    cursor.setDate(cursor.getDate() - 1);
    if (!activeDates.has(toLocalISO(cursor))) return 0;
  }
  let streak = 0;
  while (activeDates.has(toLocalISO(cursor))) {
    streak++;
    cursor.setDate(cursor.getDate() - 1);
  }
  return streak;
}

function getLastActiveDate(lang) {
  const dates = Object.values(dbState.daily_activity || {})
    .filter((a) => a.language_code === lang && (a.xp > 0 || a.drills_completed > 0 || a.words_reviewed > 0 || a.speaking_turns > 0))
    .map((a) => a.activity_date)
    .sort();
  return dates.length ? dates[dates.length - 1] : "";
}

// ---- Smart Diff Evaluator ----
function normalizeTokens(text, lang = "en") {
  let s = (text || "").trim().toLowerCase().replace(/[’`]/g, "'").replace(/[—-]/g, " ");
  s = s.replace(/[^a-zäöüß0-9'\s]/g, " ");
  const out = [];
  for (const tok of s.split(/\s+/).filter(Boolean)) {
    if (lang === "en") {
      if (EN_CONTRACTIONS[tok]) { out.push(...EN_CONTRACTIONS[tok].split(" ")); continue; }
      if (UK_US_MAP[tok]) { out.push(UK_US_MAP[tok]); continue; }
    }
    out.push(tok);
  }
  return out;
}

function levenshtein(a, b) {
  if (a === b) return 0;
  if (!a.length) return b.length;
  if (!b.length) return a.length;
  const dp = Array.from({ length: a.length + 1 }, (_, i) => [i]);
  for (let j = 1; j <= b.length; j++) dp[0][j] = j;
  for (let i = 1; i <= a.length; i++) {
    for (let j = 1; j <= b.length; j++) {
      dp[i][j] = Math.min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    }
  }
  return dp[a.length][b.length];
}

function computeDiff(uToks, tToks) {
  // LCS-based word diff
  const n = uToks.length, m = tToks.length;
  const lcs = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--) {
    for (let j = m - 1; j >= 0; j--) {
      lcs[i][j] = uToks[i] === tToks[j] ? 1 + lcs[i + 1][j + 1] : Math.max(lcs[i + 1][j], lcs[i][j + 1]);
    }
  }
  const ops = [];
  let i = 0, j = 0, matches = 0;
  while (i < n || j < m) {
    if (i < n && j < m && uToks[i] === tToks[j]) {
      ops.push({ type: "equal", text: tToks[j] });
      i++; j++; matches++;
    } else {
      const uMiss = [], tMiss = [];
      while (i < n && (j >= m || lcs[i + 1][j] >= lcs[i][j + 1]) && !(j < m && uToks[i] === tToks[j])) {
        uMiss.push(uToks[i++]);
      }
      while (j < m && (i >= n || lcs[i][j + 1] > lcs[i + 1][j]) && !(i < n && uToks[i] === tToks[j])) {
        tMiss.push(tToks[j++]);
      }
      if (uMiss.length && tMiss.length) ops.push({ type: "replace", user: uMiss.join(" "), expected: tMiss.join(" ") });
      else if (uMiss.length) ops.push({ type: "extra", user: uMiss.join(" ") });
      else if (tMiss.length) ops.push({ type: "missing", expected: tMiss.join(" ") });
    }
  }
  const ratio = n + m === 0 ? 100 : Math.round(((2 * matches) / (n + m)) * 1000) / 10;
  return { ops, ratio };
}

const MODALS = new Set(["must", "mustn't", "should", "shouldn't", "would", "wouldn't", "could", "couldn't", "may", "might", "can", "cannot", "ought"]);

const IRREGULAR_VERB_FAMILIES = [
  ["go", "goes", "went", "gone", "going"],
  ["do", "does", "did", "done", "doing"],
  ["have", "has", "had", "having"],
  ["be", "am", "is", "are", "was", "were", "been", "being"],
  ["make", "makes", "made", "making"],
  ["take", "takes", "took", "taken", "taking"],
  ["write", "writes", "wrote", "written", "writing"],
  ["see", "sees", "saw", "seen", "seeing"],
  ["run", "runs", "ran", "running"],
  ["come", "comes", "came", "coming"],
  ["get", "gets", "got", "gotten", "getting"],
  ["give", "gives", "gave", "given", "giving"],
  ["find", "finds", "found", "finding"],
  ["think", "thinks", "thought", "thinking"],
  ["know", "knows", "knew", "known", "knowing"],
  ["speak", "speaks", "spoke", "spoken", "speaking"],
  ["say", "says", "said", "saying"],
  ["buy", "buys", "bought", "buying"],
  ["bring", "brings", "brought", "bringing"],
  ["build", "builds", "built", "building"],
  ["send", "sends", "sent", "sending"],
  ["spend", "spends", "spent", "spending"],
  ["keep", "keeps", "kept", "keeping"],
  ["leave", "leaves", "left", "leaving"],
  ["feel", "feels", "felt", "feeling"],
  ["meet", "meets", "met", "meeting"],
  ["lead", "leads", "led", "leading"],
  ["understand", "understands", "understood", "understanding"],
  ["begin", "begins", "began", "begun", "beginning"],
  ["break", "breaks", "broke", "broken", "breaking"],
  ["choose", "chooses", "chose", "chosen", "choosing"],
  ["drive", "drives", "drove", "driven", "driving"],
  ["eat", "eats", "ate", "eaten", "eating"],
  ["fall", "falls", "fell", "fallen", "falling"],
  ["fly", "flies", "flew", "flown", "flying"],
  ["forget", "forgets", "forgot", "forgotten", "forgetting"],
  ["grow", "grows", "grew", "grown", "growing"],
  ["hear", "hears", "heard", "hearing"],
  ["hold", "holds", "held", "holding"],
  ["lose", "loses", "lost", "losing"],
  ["pay", "pays", "paid", "paying"],
  ["rise", "rises", "rose", "risen", "rising"],
  ["sell", "sells", "sold", "selling"],
  ["show", "shows", "showed", "shown", "showing"],
  ["sit", "sits", "sat", "sitting"],
  ["sleep", "sleeps", "slept", "sleeping"],
  ["stand", "stands", "stood", "standing"],
  ["teach", "teaches", "taught", "teaching"],
  ["tell", "tells", "told", "telling"],
  ["wear", "wears", "wore", "worn", "wearing"],
  ["win", "wins", "won", "winning"],
].map((arr) => new Set(arr));

function isInflectionMismatch(uWord, eWord) {
  const a = (uWord || "").toLowerCase(), b = (eWord || "").toLowerCase();
  if (a === b || a.length < 2 || b.length < 2) return false;
  for (const fam of IRREGULAR_VERB_FAMILIES) {
    if (fam.has(a) && fam.has(b)) return true;
  }
  if (a.length < 3 || b.length < 3) return false;
  const [shortW, longW] = a.length < b.length ? [a, b] : [b, a];
  const tail = longW.slice(shortW.length);
  if (longW.startsWith(shortW) && ["s", "es", "ed", "d", "ing", "er", "est"].includes(tail)) return true;
  if (shortW.endsWith("e") && longW.startsWith(shortW.slice(0, -1)) && ["ed", "ing", "es"].includes(longW.slice(shortW.length - 1))) return true;
  if (shortW.endsWith("y") && longW.startsWith(shortW.slice(0, -1)) && ["ies", "ied"].includes(longW.slice(shortW.length - 1))) return true;
  for (const sa of ["ing", "ed", "es", "s"]) {
    if (a.endsWith(sa) && a.length - sa.length >= 3) {
      const stem = a.slice(0, -sa.length);
      for (const sb of ["ing", "ed", "es", "s", ""]) {
        if (b === stem + sb || b === `${stem}e${sb}`) return true;
      }
    }
  }
  return false;
}

function isWordOrderError(uToks, tToks) {
  if (uToks.length < 3 || tToks.length < 3) return false;
  if ([...uToks].sort().join(" ") === [...tToks].sort().join(" ")) return true;
  const tSet = new Set(tToks);
  const overlap = [...new Set(uToks)].filter((w) => tSet.has(w)).length;
  if (overlap >= Math.max(3, Math.floor(tSet.size * 0.8)) && Math.abs(uToks.length - tToks.length) <= 1) {
    const shared = uToks.filter((w) => tSet.has(w));
    const tPos = Object.fromEntries(tToks.map((w, idx) => [w, idx]));
    let inv = 0;
    for (let i = 0; i < shared.length - 1; i++) {
      if ((tPos[shared[i]] ?? 0) > (tPos[shared[i + 1]] ?? 0)) inv++;
    }
    if (inv >= 1) return true;
  }
  return false;
}

function suggestRemediation({ category, targetText = "", topicId = "", languageCode = "en", missingVocab = [] }) {
  if (category === "Лексика") {
    const wordsNote = missingVocab?.length ? ` (${missingVocab.slice(0, 3).join(", ")})` : "";
    return {
      category: "Лексика",
      topic_id: topicId || (languageCode === "de" ? "de_a1_start" : "en_a1_foundations"),
      unit_label: "🃏 Слова главы / Колоды Oxford (Quizlet)",
      practice_mode: "vocab",
      tip: `Здесь дело в подборе слов${wordsNote}, а не в грамматике. Потренируйте лексику в Quizlet или сохраните слово в словарь!`,
    };
  }
  if (languageCode === "de") {
    return {
      category,
      topic_id: topicId || "de_a1_start",
      unit_label: "Unit 1 · Основы немецкого (V2 & артикли)",
      practice_mode: category === "Порядок слов" ? "builder" : "cloze",
      tip: "Повторите правило V2 и артикли der/die/das в Unit 1.",
    };
  }
  const low = (targetText || "").toLowerCase();
  if (category === "Артикли") {
    return {
      category,
      topic_id: "en_b1_articles_preps",
      unit_label: "Unit 6 · Артикли и предлоги",
      practice_mode: "cloze",
      tip: "Ошибка в артиклях (a / an / the / Ø). Закрепите правила Unit 6!",
    };
  }
  if (category === "Предлоги") {
    return {
      category,
      topic_id: "en_b1_articles_preps",
      unit_label: "Unit 6 · Артикли и предлоги",
      practice_mode: "cloze",
      tip: "Ошибка в предлоге. Повторите устойчивое управление в Unit 6!",
    };
  }
  if (category === "Порядок слов") {
    if (/(never have|rarely |seldom |not only |only after|only when|little did|no sooner|had we |should you |were i )/i.test(low)) {
      return {
        category,
        topic_id: "en_c1_inversion",
        unit_label: "Unit 14 · Inversion (Инверсия)",
        practice_mode: "builder",
        tip: "Порядок слов при инверсии. Отработайте сборку фраз в Unit 14!",
      };
    }
    if (/(could you tell me|do you know|asked me whether|asked me when|asked me if)/i.test(low)) {
      return {
        category,
        topic_id: "en_c1_reported_hedging",
        unit_label: "Unit 16 · Косвенные вопросы",
        practice_mode: "builder",
        tip: "В косвенном вопросе прямой порядок слов (where the lab IS). Повторите Unit 16!",
      };
    }
    return {
      category,
      topic_id: "en_a1_foundations",
      unit_label: "Unit 1 · Порядок слов (SVO)",
      practice_mode: "builder",
      tip: "Сбой порядка слов. Закрепите архитектуру SVO в режиме «Сборка фразы» (Unit 1)!",
    };
  }
  if (category === "Окончания и формы") {
    if (/(suggest|avoid|worth|stop|used to|look forward|end up|put off)/i.test(low)) {
      return {
        category,
        topic_id: "en_b2_gerund_infinitive",
        unit_label: "Unit 9 · Gerund (V-ing) vs Infinitive",
        practice_mode: "cloze",
        tip: "Ошибка в окончании / форме глагола (-ing vs to V1). Повторите Unit 9!",
      };
    }
    return {
      category,
      topic_id: "en_a1_foundations",
      unit_label: "Unit 1 · Окончания и Present Simple",
      practice_mode: "cloze",
      tip: "Ошибка в окончании (-s / -es / -ed / -ing). Повторите правила окончаний в Unit 1!",
    };
  }
  if (category === "Модальные") {
    return {
      category,
      topic_id: "en_b1_modals",
      unit_label: "Unit 5 · Модальные глаголы",
      practice_mode: "cloze",
      tip: "Ошибка в модальном глаголе. Повторите Unit 5!",
    };
  }
  if (category === "Времена") {
    if (/(if |unless |would have)/i.test(low)) {
      return {
        category,
        topic_id: "en_b2_conditionals",
        unit_label: "Unit 11 · Conditionals (0–3 & Mixed)",
        practice_mode: "cloze",
        tip: "Ошибка во временах условного предложения. Повторите Unit 11!",
      };
    }
    if (/(was |were |been |by the time)/i.test(low)) {
      return {
        category,
        topic_id: "en_b1_continuous_narrative",
        unit_label: "Unit 4 · Continuous & Past Perfect",
        practice_mode: "cloze",
        tip: "Ошибка в Continuous / Past Perfect. Закрепите в Unit 4!",
      };
    }
    return {
      category,
      topic_id: "en_b1_perfect_vs_past",
      unit_label: "Unit 3 · Present Perfect vs Past Simple",
      practice_mode: "cloze",
      tip: "Ошибка во времени глагола. Повторите контраст времён в Unit 3!",
    };
  }
  return {
    category,
    topic_id: topicId || "en_b2_connectors",
    unit_label: "Повторить главу учебника",
    practice_mode: "cloze",
    tip: `Закрепите тему «${category}» в учебнике и серии упражнений.`,
  };
}

function evaluateAnswerLocal({ user_answer, target_text, alternatives = [], language_code = "en", error_category = "Грамматика", mode = "typing" }) {
  const uToks = normalizeTokens(user_answer, language_code);
  if (!uToks.length) {
    return {
      status: "incorrect", is_correct: false, score: 0, matched_target: target_text,
      diff: [{ type: "missing", expected: target_text }], inferred_category: error_category,
      feedback_short: "Ответ пуст — попробуйте ввести или произнести фразу.",
    };
  }
  const cands = [target_text, ...(alternatives || []).filter(Boolean)];
  let best = { score: -1, ops: [], target: target_text, tToks: [] };
  for (const c of cands) {
    const tToks = normalizeTokens(c, language_code);
    const { ops, ratio } = computeDiff(uToks, tToks);
    if (ratio > best.score) best = { score: ratio, ops, target: c, tToks };
  }
  if (best.score === 100) {
    return { status: "correct", is_correct: true, score: 100, matched_target: best.target, diff: best.ops, inferred_category: error_category, feedback_short: "Отлично! Точное совпадение." };
  }
  // Typo, inflection/ending, word order, vocabulary & grammar category detection
  const FUNC_WORDS = new Set([
    ...ARTICLES, ...PREPOSITIONS, ...MODALS, ...AUXILIARIES,
    "i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them",
    "my", "your", "his", "its", "our", "their", "this", "that", "these", "those",
    "and", "or", "but", "so", "if", "when", "while", "because", "although", "though",
    "whereas", "not", "no", "very", "too", "as", "than", "then", "there", "here",
    "who", "which", "what", "where", "how", "why", "all", "some", "any", "every",
    "each", "more", "most", "much", "many", "few", "little", "other", "another",
  ]);
  let onlyMinorTypo = true;
  let hasInflectionError = false;
  const changed = [];
  const changedUser = [];
  const changedExpected = [];
  for (const op of best.ops) {
    if (op.type === "equal") continue;
    if (op.type === "replace") {
      const uw = op.user.split(" "), ew = op.expected.split(" ");
      changed.push(...uw, ...ew);
      changedUser.push(...uw);
      changedExpected.push(...ew);
      if (uw.length === 1 && ew.length === 1 && isInflectionMismatch(uw[0], ew[0])) {
        hasInflectionError = true;
        onlyMinorTypo = false;
      } else if (uw.length === 1 && ew.length === 1 && levenshtein(uw[0], ew[0]) <= 1 && ew[0].length >= 4) {
        // minor typo
      } else {
        for (const u1 of uw) {
          if (ew.some((e1) => isInflectionMismatch(u1, e1))) hasInflectionError = true;
        }
        onlyMinorTypo = false;
      }
    } else if (op.type === "extra") {
      const uw = op.user.split(" ");
      changed.push(...uw);
      changedUser.push(...uw);
      onlyMinorTypo = false;
    } else {
      const ew = op.expected.split(" ");
      changed.push(...ew);
      changedExpected.push(...ew);
      onlyMinorTypo = false;
    }
  }
  const uTokSet = new Set(uToks.map((w) => w.toLowerCase()));
  const tTokSet = new Set(best.tToks.map((w) => w.toLowerCase()));
  const contentExpected = changedExpected.filter((w) => w.length >= 3 && !FUNC_WORDS.has(w.toLowerCase()) && !uTokSet.has(w.toLowerCase()));
  const contentUser = changedUser.filter((w) => w.length >= 3 && !FUNC_WORDS.has(w.toLowerCase()) && !tTokSet.has(w.toLowerCase()));

  let cat = error_category || "Грамматика";
  if (onlyMinorTypo) cat = "Орфография";
  else if (isWordOrderError(uToks, best.tToks)) cat = "Порядок слов";
  else if (changed.length && changed.every((w) => ARTICLES.has(w))) cat = "Артикли";
  else if (changed.length && changed.every((w) => PREPOSITIONS.has(w))) cat = "Предлоги";
  else if (hasInflectionError && contentExpected.length <= 1) cat = "Окончания и формы";
  else if (contentExpected.length && !hasInflectionError && ((!changed.some((w) => MODALS.has(w)) && !changed.some((w) => AUXILIARIES.has(w))) || contentExpected.length >= 2)) {
    cat = "Лексика";
  }
  else if (hasInflectionError) cat = "Окончания и формы";
  else if (changed.some((w) => MODALS.has(w))) cat = "Модальные";
  else if (changed.some((w) => AUXILIARIES.has(w))) cat = "Времена";
  else if (cat === "Окончания и формы" && !hasInflectionError) cat = contentExpected.length ? "Лексика" : "Конструкции";

  let dynamic_explanation_ru = "";
  if (cat === "Лексика" && contentExpected.length) {
    const expStr = [...new Set(contentExpected)].slice(0, 4).join(", ");
    const usrStr = [...new Set(contentUser)].slice(0, 3).join(", ");
    dynamic_explanation_ru = usrStr
      ? `Ошибка в подборе лексики (а не в грамматике): вместо «${usrStr}» здесь точнее «${expStr}».`
      : `Ошибка в подборе лексики: не хватило ключевых слов «${expStr}».`;
  }

  if ((mode === "speaking" || mode === "shadowing") && best.score >= 90) {
    return { status: "correct", is_correct: true, score: best.score, matched_target: best.target, diff: best.ops, inferred_category: cat, feedback_short: `Отличное произношение! Точность: ${Math.round(best.score)}%.` };
  }
  if (onlyMinorTypo) {
    return { status: "typo", is_correct: true, score: best.score, matched_target: best.target, diff: best.ops, inferred_category: "Орфография", feedback_short: "Засчитано с небольшой опечаткой." };
  }
  return { status: "incorrect", is_correct: false, score: best.score, matched_target: best.target, diff: best.ops, inferred_category: cat, missing_vocab: contentExpected, wrong_vocab: contentUser, dynamic_explanation_ru, feedback_short: `Есть неточность (${cat}). Разберите отличие ниже.` };
}

// ---- Direct Browser Gemini REST API ----
function extractJson(text) {
  const s = (text || "").trim();
  const fence = s.match(/```(?:json)?\s*(\{[\s\S]*?\})\s*```/);
  const candidate = fence ? fence[1] : (s.match(/\{[\s\S]*\}/)?.[0] || s);
  try { return JSON.parse(candidate); } catch (_) { return null; }
}

async function callDirectLLM(settings, systemPrompt, userPrompt, { expectJson = false, pdfBase64 = "" } = {}) {
  const provider = (settings.ai_provider || "gemini").toLowerCase();
  if (provider === "offline") return { text: null, error: "offline_mode" };

  try {
    if (provider === "gemini") {
      const key = (settings.gemini_api_key || "").trim();
      if (!key) return { text: null, error: "missing_gemini_key" };
      const model = (settings.gemini_model || "gemini-3.5-flash-lite").trim();
      const url = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent`;
      const parts = [];
      if (pdfBase64) parts.push({ inlineData: { mimeType: "application/pdf", data: pdfBase64 } });
      parts.push({ text: userPrompt });
      const body = {
        systemInstruction: { parts: [{ text: systemPrompt }] },
        contents: [{ role: "user", parts }],
        generationConfig: { temperature: 0.6, ...(expectJson ? { responseMimeType: "application/json" } : {}) },
      };
      const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": key },
        body: JSON.stringify(body),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) return { text: null, error: `HTTP ${res.status}: ${data?.error?.message || JSON.stringify(data).slice(0, 220)}` };
      const text = (data.candidates?.[0]?.content?.parts || []).map((p) => p.text || "").join("").trim();
      return { text, error: null };
    }

    if (provider === "openai") {
      const key = (settings.openai_api_key || "").trim();
      if (!key) return { text: null, error: "missing_openai_key" };
      const res = await fetch("https://api.openai.com/v1/chat/completions", {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: `Bearer ${key}` },
        body: JSON.stringify({
          model: settings.openai_model || "gpt-4o-mini",
          messages: [{ role: "system", content: systemPrompt }, { role: "user", content: userPrompt }],
          ...(expectJson ? { response_format: { type: "json_object" } } : {}),
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) return { text: null, error: `HTTP ${res.status}: ${data?.error?.message || ""}` };
      return { text: data.choices?.[0]?.message?.content?.trim() || "", error: null };
    }

    return { text: null, error: "На GitHub Pages используйте Google Gemini API (работает напрямую из браузера)" };
  } catch (e) {
    return { text: null, error: String(e.message || e) };
  }
}

function logErrorLocal({ language_code, user_answer, correct_answer, category, prompt_ru = "", explanation_ru = "", exercise_id = "", source = "drill" }) {
  const existing = dbState.error_journal.find(
    (e) => e.language_code === language_code && e.status === "active" && e.correct_answer.toLowerCase() === correct_answer.trim().toLowerCase()
  );
  const now = new Date().toISOString();
  if (existing) {
    existing.user_answer = user_answer.trim();
    existing.mistake_count += 1;
    existing.rehab_streak = 0;
    existing.category = category;
    existing.updated_at = now;
    saveDB();
    return existing;
  }
  const item = {
    id: nextId(), language_code, exercise_id, source, prompt_ru,
    user_answer: user_answer.trim(), correct_answer: correct_answer.trim(),
    category, explanation_ru, mistake_count: 1, rehab_streak: 0, last_rehab_date: "",
    status: "active", created_at: now, updated_at: now,
  };
  dbState.error_journal.unshift(item);
  saveDB();
  return item;
}

// ---- Browser PDF.js Loader ----
let pdfjsLibPromise = null;
async function loadPdfJs() {
  if (!pdfjsLibPromise) {
    pdfjsLibPromise = import("https://cdn.jsdelivr.net/npm/pdfjs-dist@4.8.69/build/pdf.min.mjs").then((lib) => {
      lib.GlobalWorkerOptions.workerSrc = "https://cdn.jsdelivr.net/npm/pdfjs-dist@4.8.69/build/pdf.worker.min.mjs";
      return lib;
    });
  }
  return pdfjsLibPromise;
}

export const localEngine = {
  async health() {
    await ensureInit();
    return { ok: true, mode: "static_pwa", lan_ip: window.location.host };
  },

  async bootstrap(lang) {
    await ensureInit();
    const today = todayISO();
    const todayAct = dbState.daily_activity[`${today}_${lang}`] || {
      activity_date: today, language_code: lang, xp: 0, drills_completed: 0, words_reviewed: 0, speaking_turns: 0, minutes_spent: 0,
    };

    const dayNames = ["Вс", "Пн", "Вт", "Ср", "Чт", "Пт", "Сб"];
    const weekly = [];
    for (let i = 6; i >= 0; i--) {
      const d = new Date();
      d.setDate(d.getDate() - i);
      const iso = toLocalISO(d);
      const a = dbState.daily_activity[`${iso}_${lang}`];
      weekly.push({ date: iso, label: dayNames[d.getDay()], xp: a?.xp || 0, minutes: a?.minutes_spent || 0, drills: a?.drills_completed || 0 });
    }

    const vocab = dbState.vocabulary.filter((v) => v.language_code === lang);
    const newLimit = Math.max(1, Number(dbState.settings.daily_new_words_limit || 50));
    const dueRevs = vocab.filter((v) => (v.repetitions > 0 && v.next_review_date <= today) || (v.repetitions === 0 && v.last_reviewed_at));
    const introducedToday = vocab.filter((v) => v.repetitions <= 1 && v.last_reviewed_at && v.last_reviewed_at.startsWith(today)).length;
    const unseenCount = vocab.filter((v) => v.repetitions === 0 && !v.last_reviewed_at).length;
    const vocabDue = dueRevs.length + Math.min(unseenCount, Math.max(0, newLimit - introducedToday));
    const errors = dbState.error_journal.filter((e) => e.language_code === lang);
    const activeErrs = errors.filter((e) => e.status === "active");
    const progVals = Object.values(dbState.exercise_progress || {}).filter((p) => p.language_code === lang);
    const totAtt = progVals.reduce((a, p) => a + p.attempts, 0);
    const totCorr = progVals.reduce((a, p) => a + p.correct_count, 0);
    const exDueSrs = progVals.filter((p) => (p.correct_count || 0) > 0 && p.srs_next_date && p.srs_next_date <= today).length;
    const studiedExTotal = progVals.filter((p) => (p.correct_count || 0) > 0).length;
    const srsWarmupDue = dueRevs.length + exDueSrs;

    const exList = allExercises(lang);
    const chaptersMap = seedCache.textbook_chapters || {};
    const topics = allTopics(lang).map((t) => {
      const tEx = exList.filter((e) => e.topic_id === t.id);
      const done = tEx.filter((e) => (dbState.exercise_progress[e.id]?.correct_count || 0) > 0).length;
      const ch = chaptersMap[t.id];
      return {
        ...t,
        exercise_count: tEx.length,
        completed_count: done,
        progress_pct: tEx.length ? Math.round((done / tEx.length) * 100) : 0,
        unit_number: ch?.unit_number ?? null,
        part_title: ch?.part_title || (t.is_custom ? "Часть IV · Мои загруженные главы" : ""),
        source_inspiration: ch?.source_inspiration || "",
        reading_minutes: ch?.reading_minutes || 4,
        has_textbook: Boolean(ch),
      };
    });

    const s = { ...dbState.settings };
    s.has_gemini_key = Boolean((s.gemini_api_key || "").trim());
    s.has_openai_key = Boolean((s.openai_api_key || "").trim());
    s.has_gist_token = Boolean((s.widget_gist_token || "").trim());

    const allAct = Object.values(dbState.daily_activity || {}).filter((a) => a.language_code === lang);
    const totalMinutes = Math.round(allAct.reduce((sum, a) => sum + Number(a.minutes_spent || 0), 0) * 10) / 10;
    const totalDrills = allAct.reduce((sum, a) => sum + Number(a.drills_completed || 0), 0);
    const totalWordsReviewed = allAct.reduce((sum, a) => sum + Number(a.words_reviewed || 0), 0);
    const vocabMastered = vocab.filter((v) => v.repetitions >= 2).length;
    const vocabStudied = vocab.filter((v) => v.repetitions >= 1).length;

    const dailyTarget = Math.max(5, Math.round(Number(s.daily_quest_target || 30)));
    const dailyMinCredit = Math.min(15, dailyTarget);
    const dailyDone = Number(todayAct.drills_completed || 0) + Number(todayAct.words_reviewed || 0) + Number(todayAct.speaking_turns || 0);
    const dailyRemaining = Math.max(0, dailyTarget - dailyDone);
    const dailyPct = dailyTarget ? Math.min(100, Math.round((dailyDone / dailyTarget) * 100)) : 100;
    const dayCredited = dailyDone >= dailyMinCredit;

    // Textbook-driven mastery metrics (Units, Level Journey, Idioms, Collocations, Words, Hours)
    let tbProg = {};
    try { tbProg = JSON.parse(s.textbook_progress_json || "{}") || {}; } catch (_) { tbProg = {}; }
    const orderedUnits = topics.filter((t) => t.unit_number).sort((a, b) => a.unit_number - b.unit_number);
    const unitPool = orderedUnits.length ? orderedUnits : topics;
    const unitPct = (t) => {
      const tp = tbProg[t.id] || {};
      const sc = (tp.theory_read ? 25 : 0) + (tp.quiz_passed ? 25 : 0) + Math.round(((t.progress_pct || 0) / 100) * 50);
      return Math.max(t.progress_pct || 0, Math.min(100, sc));
    };

    const unitsTotal = Math.max(1, unitPool.length);
    const unitsDone = unitPool.filter((t) => unitPct(t) >= 80).length;
    const unitsLeft = Math.max(0, unitsTotal - unitsDone);
    const unitsPct = Math.min(100, Math.round((unitsDone / unitsTotal) * 100));

    const nextUnitObj = unitPool.find((t) => unitPct(t) < 80) || unitPool[0] || null;
    const nextUnit = nextUnitObj
      ? { id: nextUnitObj.id, unit_number: nextUnitObj.unit_number, title: nextUnitObj.title, level: nextUnitObj.level }
      : null;

    const partDefs = [
      ["I", "A1–B1", orderedUnits.filter((t) => t.unit_number <= 7)],
      ["II", "B2", orderedUnits.filter((t) => t.unit_number >= 8 && t.unit_number <= 13)],
      ["III", "C1", orderedUnits.filter((t) => t.unit_number >= 14 && t.unit_number <= 17)],
      ["IV", "JKU AI", orderedUnits.filter((t) => t.unit_number >= 18 && t.unit_number <= 22)],
      ["V", "Лексика B2–C1", orderedUnits.filter((t) => t.unit_number >= 23 && t.unit_number <= 26)],
      ["VI", "C2 Proficiency", orderedUnits.filter((t) => t.unit_number >= 27)],
    ];
    const partsProgress = partDefs
      .filter(([, , list]) => list.length > 0)
      .map(([code, label, list]) => ({
        code,
        label,
        done: list.filter((t) => unitPct(t) >= 80).length,
        total: list.length,
      }));
    const pMap = Object.fromEntries(partsProgress.map((p) => [p.label, p]));
    let currentLevel = "A1";
    if (unitsDone >= 2) currentLevel = "A2";
    if (pMap["A1–B1"] && pMap["A1–B1"].done >= Math.max(1, pMap["A1–B1"].total - 1)) currentLevel = "B1";
    if (pMap["B2"] && pMap["B2"].done >= Math.max(1, pMap["B2"].total - 1)) currentLevel = "B2";
    if (pMap["C1"] && pMap["C1"].done >= Math.max(1, pMap["C1"].total - 1)) currentLevel = "C1";
    if (pMap["JKU AI"] && pMap["JKU AI"].done >= Math.max(1, pMap["JKU AI"].total - 1) && unitsDone >= 20) currentLevel = "C1+";
    if (pMap["C2 Proficiency"] && pMap["C2 Proficiency"].done >= Math.max(1, pMap["C2 Proficiency"].total - 1) && unitsDone >= 26) currentLevel = "C2";

    const isIdiomCard = (v) => /idiom|phrasal/i.test(v.part_of_speech || "") || /идиом/i.test(v.topic_tag || "");
    const idiomCards = vocab.filter(isIdiomCard);
    const collocCards = vocab.filter(
      (v) =>
        !isIdiomCard(v) &&
        (/collocation|construction|phrase|connector|modal/i.test(v.part_of_speech || "") || (v.term || "").trim().includes(" "))
    );
    const idiomsTotal = idiomCards.length;
    const idiomsDone = idiomCards.filter((v) => (v.repetitions || 0) >= 1).length;
    const idiomsLeft = Math.max(0, idiomsTotal - idiomsDone);
    const idiomsPct = idiomsTotal ? Math.min(100, Math.round((idiomsDone / idiomsTotal) * 100)) : 100;

    const collocationsTotal = collocCards.length;
    const collocationsDone = collocCards.filter((v) => (v.repetitions || 0) >= 1).length;
    const collocationsLeft = Math.max(0, collocationsTotal - collocationsDone);
    const collocationsPct = collocationsTotal ? Math.min(100, Math.round((collocationsDone / collocationsTotal) * 100)) : 100;

    const isLegacyTitle = !s.goal_title || s.goal_title === "Уверенный C1 для учёбы в JKU AI" || s.goal_title === "Пройти весь учебник (A1 → C1+ & JKU AI)";
    const hoursTarget = Math.max(1, Number((["60", "120"].includes(s.goal_target_hours) && isLegacyTitle) ? 80 : (s.goal_target_hours || 80)));
    const hoursDone = Math.round((totalMinutes / 60) * 10) / 10;
    const hoursLeft = Math.round(Math.max(0, hoursTarget - hoursDone) * 10) / 10;
    const hoursPct = Math.min(100, Math.round((hoursDone / hoursTarget) * 100));

    const wordsTarget = Math.max(
      10,
      Math.round(Number((!s.goal_target_words || ["1000", "286", "540", "588"].includes(s.goal_target_words)) && vocab.length > 0 ? vocab.length : (s.goal_target_words || vocab.length || 642)))
    );
    const wordsDone = vocabStudied;
    const wordsLeft = Math.max(0, wordsTarget - wordsDone);
    const wordsPct = Math.min(100, Math.round((wordsDone / wordsTarget) * 100));

    const topicsTarget = (!s.goal_target_topics || ["14", "22", "26"].includes(s.goal_target_topics)) ? unitsTotal : Math.max(1, Math.round(Number(s.goal_target_topics)));
    const topicsDone = unitsDone;
    const topicsLeft = Math.max(0, topicsTarget - topicsDone);
    const topicsPct = Math.min(100, Math.round((topicsDone / topicsTarget) * 100));

    const drillsTarget = Math.max(20, Math.round(Number(s.goal_target_drills || 1000)));
    const drillsDone = totalDrills;
    const drillsLeft = Math.max(0, drillsTarget - drillsDone);
    const drillsPct = Math.min(100, Math.round((drillsDone / drillsTarget) * 100));

    const overallPct = Math.round(unitsPct * 0.4 + hoursPct * 0.2 + wordsPct * 0.2 + idiomsPct * 0.1 + collocationsPct * 0.1);
    const deadlineStr = (s.goal_deadline || "").trim();
    let daysToDeadline = null;
    let estDailyMinutesNeeded = null;
    if (deadlineStr) {
      const dTarget = new Date(`${deadlineStr}T00:00:00`);
      const dNow = new Date(`${today}T00:00:00`);
      if (!Number.isNaN(dTarget.getTime())) {
        daysToDeadline = Math.max(0, Math.round((dTarget - dNow) / 86400000));
        if (daysToDeadline > 0 && hoursLeft > 0) {
          estDailyMinutesNeeded = Math.round((hoursLeft * 60) / daysToDeadline);
        }
      }
    }

    const goalProgress = {
      title: isLegacyTitle ? "Пройти весь учебник (A1 → C2 & JKU AI)" : s.goal_title,
      current_level: currentLevel,
      target_level: isLegacyTitle && s.goal_target_level === "C1+" ? "C2" : (s.goal_target_level || "C2"),
      deadline: deadlineStr,
      days_to_deadline: daysToDeadline,
      est_daily_minutes_needed: estDailyMinutesNeeded,
      daily_done: dailyDone,
      daily_target: dailyTarget,
      daily_min_credit: dailyMinCredit,
      daily_remaining: dailyRemaining,
      daily_pct: dailyPct,
      practiced_today: dailyDone > 0,
      day_credited: dayCredited,
      daily_completed: dailyDone >= dailyTarget,
      hours_done: hoursDone,
      hours_target: hoursTarget,
      hours_left: hoursLeft,
      hours_pct: hoursPct,
      words_done: wordsDone,
      words_mastered: vocabMastered,
      words_target: wordsTarget,
      words_left: wordsLeft,
      words_pct: wordsPct,
      idioms_done: idiomsDone,
      idioms_total: idiomsTotal,
      idioms_left: idiomsLeft,
      idioms_pct: idiomsPct,
      collocations_done: collocationsDone,
      collocations_total: collocationsTotal,
      collocations_left: collocationsLeft,
      collocations_pct: collocationsPct,
      topics_done: topicsDone,
      topics_target: topicsTarget,
      topics_left: topicsLeft,
      topics_pct: topicsPct,
      units_done: unitsDone,
      units_total: unitsTotal,
      units_left: unitsLeft,
      units_pct: unitsPct,
      parts_progress: partsProgress,
      next_unit: nextUnit,
      drills_done: drillsDone,
      drills_target: drillsTarget,
      drills_left: drillsLeft,
      drills_pct: drillsPct,
      overall_pct: overallPct,
    };

    // Weak-spots breakdown enriched with direct Textbook remediation links
    const weakMap = {};
    const weakSample = {};
    for (const e of activeErrs) {
      weakMap[e.category] = (weakMap[e.category] || 0) + (e.mistake_count || 1);
      if (!weakSample[e.category]) weakSample[e.category] = e;
    }
    const weakSpots = Object.entries(weakMap)
      .map(([category, count]) => {
        const sample = weakSample[category];
        const orig = exList.find((x) => x.id === sample?.exercise_id);
        return {
          category,
          count,
          remediation: suggestRemediation({
            category,
            targetText: sample?.correct_answer || "",
            topicId: orig?.topic_id || "",
            languageCode: lang,
          }),
        };
      })
      .sort((a, b) => b.count - a.count);

    return {
      language: lang,
      settings: s,
      streak: calcStreak(lang),
      today: todayAct,
      weekly,
      goal_progress: goalProgress,
      stats: {
        vocab_total: vocab.length,
        vocab_due: vocabDue,
        vocab_mastered: vocabMastered,
        vocab_studied: vocabStudied,
        srs_warmup_due: srsWarmupDue,
        studied_total: vocabStudied + studiedExTotal,
        active_errors: activeErrs.length,
        resolved_errors: errors.filter((e) => e.status === "resolved").length,
        writing_count: dbState.writing_submissions.filter((w) => w.language_code === lang).length,
        accuracy: totAtt ? Math.round((totCorr / totAtt) * 100) : 100,
        total_attempts: totAtt,
        total_minutes: totalMinutes,
        total_drills: totalDrills,
        total_words_reviewed: totalWordsReviewed,
      },
      topics,
      weak_spots: weakSpots,
      scenarios: seedCache.scenarios.filter((sc) => sc.language_code === lang),
    };
  },

  async getWidgetPayload(lang) {
    const boot = await this.bootstrap(lang);
    const g = boot.goal_progress;
    return {
      brand: boot.settings.brand_name || "Pavlingo",
      user_name: boot.settings.user_name || "Павел",
      language: lang,
      date: todayISO(),
      last_active_date: getLastActiveDate(lang),
      updated_at: new Date().toISOString(),
      streak: boot.streak,
      practiced_today: g.practiced_today,
      day_credited: g.day_credited,
      daily_min_credit: g.daily_min_credit,
      daily_completed: g.daily_completed,
      daily_done: g.daily_done,
      daily_target: g.daily_target,
      daily_remaining: g.daily_remaining,
      daily_pct: g.daily_pct,
      today_xp: boot.today.xp || 0,
      today_words: boot.today.words_reviewed || 0,
      today_drills: boot.today.drills_completed || 0,
      goal_title: g.title,
      goal_deadline: g.deadline,
      days_to_deadline: g.days_to_deadline,
      overall_pct: g.overall_pct,
      hours_done: g.hours_done,
      hours_target: g.hours_target,
      hours_left: g.hours_left,
      words_done: g.words_done,
      words_target: g.words_target,
      words_left: g.words_left,
      topics_done: g.topics_done,
      topics_target: g.topics_target,
      topics_left: g.topics_left,
      drills_done: g.drills_done,
      drills_target: g.drills_target,
      drills_left: g.drills_left,
    };
  },

  async getDailyQuest({ lang, count = 30 }) {
    await ensureInit();
    const targetCount = Math.max(5, Math.min(60, Number(count || 30)));
    const today = todayISO();
    const shuffle = (arr) => {
      const a = [...arr];
      for (let i = a.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [a[i], a[j]] = [a[j], a[i]];
      }
      return a;
    };

    // 1) Active errors for rehab (enrich with full exercise alternatives & native_variant!)
    const exByIdMap = new Map(allExercises(lang).map((e) => [e.id, e]));
    const errLimit = Math.min(4, Math.max(1, Math.floor(targetCount / 7)));
    const errTasks = dbState.error_journal
      .filter((e) => e.language_code === lang && e.status === "active")
      .sort((a, b) => (b.mistake_count || 1) - (a.mistake_count || 1))
      .slice(0, errLimit)
      .map((er) => {
        const orig = exByIdMap.get(er.exercise_id);
        const fullTarget = orig?.target_text || er.correct_answer;
        return {
          task_type: "weak_spot",
          id: er.exercise_id || `err_${er.id}`,
          error_id: er.id,
          topic_id: "weak_spots",
          topic_title: `Работа над ошибками • ${er.category}`,
          language_code: er.language_code,
          prompt_ru: er.prompt_ru || orig?.prompt_ru || `Исправьте фразу (было: «${er.user_answer}»)`,
          target_text: fullTarget,
          alternatives: orig?.alternatives || [],
          native_variant: orig?.native_variant || fullTarget,
          hint: `Категория: ${er.category} • Реабилитация: ${er.rehab_streak}/3`,
          explanation_ru: er.explanation_ru || orig?.explanation_ru || `Ошибок ранее: ${er.mistake_count}`,
          error_category: er.category,
          cloze_sentence: orig?.cloze_sentence || "",
          cloze_answer: orig?.cloze_answer || "",
        };
      });

    // 2) Vocabulary 4-choice SRS quiz (~30%)
    const vocabLimit = Math.max(3, Math.round(targetCount * 0.30));
    const allVocab = dbState.vocabulary
      .filter((v) => v.language_code === lang)
      .sort((a, b) => {
        const tier = (v) => (v.repetitions > 0 && v.next_review_date <= today ? 0 : v.repetitions === 0 && !v.last_reviewed_at ? 1 : 2);
        return (tier(a) - tier(b)) || (Math.random() - 0.5);
      });

    const vocabTasks = [];
    if (allVocab.length >= 4) {
      allVocab.slice(0, vocabLimit).forEach((v, idxV) => {
        const distractors = shuffle(
          allVocab.filter((x) => x.id !== v.id && x.translation_ru.toLowerCase() !== v.translation_ru.toLowerCase())
        ).slice(0, 3);
        const direction = idxV % 2 === 0 ? "en_to_ru" : "ru_to_en";
        const options = shuffle(
          direction === "en_to_ru"
            ? [{ label: v.translation_ru, is_correct: true }, ...distractors.map((d) => ({ label: d.translation_ru, is_correct: false }))]
            : [{ label: v.term, is_correct: true }, ...distractors.map((d) => ({ label: d.term, is_correct: false }))]
        );
        vocabTasks.push({
          task_type: "vocab_choice",
          direction,
          vocab_id: v.id,
          id: `vq_${v.id}`,
          language_code: lang,
          term: v.term,
          translation_ru: v.translation_ru,
          ipa: v.ipa || "",
          topic_tag: v.topic_tag || "Словарь",
          example_target: v.example_target || "",
          example_ru: v.example_ru || "",
          options,
        });
      });
    }

    // 3) Auto-injected adaptive reinforcement exercises for top active weak categories (e.g. Артикли, Порядок слов, Окончания!)
    const topicsById = Object.fromEntries(allTopics(lang).map((t) => [t.id, t]));
    const fullExPool = allExercises(lang)
      .map((e) => ({
        ...e,
        topic_title: topicsById[e.topic_id]?.title || "",
        _cc: dbState.exercise_progress[e.id]?.correct_count || 0,
      }))
      .sort((a, b) => (a._cc - b._cc) || (Math.random() - 0.5));

    const weakCatCounts = {};
    const weakCatSample = {};
    for (const e of dbState.error_journal.filter((x) => x.language_code === lang && x.status === "active")) {
      weakCatCounts[e.category] = (weakCatCounts[e.category] || 0) + (e.mistake_count || 1);
      if (!weakCatSample[e.category]) weakCatSample[e.category] = e;
    }
    const topWeakCats = Object.entries(weakCatCounts).sort((a, b) => b[1] - a[1]).slice(0, 2);
    const adaptiveTasks = [];
    const usedExIds = new Set(errTasks.map((t) => t.id));
    for (const [wCat] of topWeakCats) {
      const sample = weakCatSample[wCat];
      const origEx = exByIdMap.get(sample?.exercise_id);
      const rem = suggestRemediation({
        category: wCat,
        targetText: sample?.correct_answer || "",
        topicId: origEx?.topic_id || "",
        languageCode: lang,
      });
      const matches = fullExPool.filter((e) => e.topic_id === rem.topic_id && !usedExIds.has(e.id));
      for (const m of matches.slice(0, 2)) {
        usedExIds.add(m.id);
        adaptiveTasks.push({
          ...m,
          task_type: rem.practice_mode || "cloze",
          topic_title: `🎯 Закрепление: ${wCat} (${rem.unit_label})`,
          adaptive_category: wCat,
        });
      }
    }

    // 4) Remaining general exercises across cloze, builder, typing, dictation
    const exNeeded = Math.max(1, targetCount - errTasks.length - adaptiveTasks.length - vocabTasks.length);
    const exPool = fullExPool.filter((e) => !usedExIds.has(e.id));

    const modesCycle = ["cloze", "builder", "typing", "dictation", "cloze", "typing", "builder"];
    const exTasks = [];
    for (let i = 0; i < exNeeded && exPool.length; i++) {
      exTasks.push({ ...exPool[i % exPool.length], task_type: modesCycle[i % modesCycle.length] });
    }

    const buckets = [
      vocabTasks,
      adaptiveTasks,
      exTasks.filter((t) => t.task_type === "cloze"),
      exTasks.filter((t) => t.task_type === "builder"),
      exTasks.filter((t) => t.task_type === "typing"),
      exTasks.filter((t) => t.task_type === "dictation"),
      errTasks,
    ];
    const interleaved = [];
    while (interleaved.length < targetCount && buckets.some((b) => b.length)) {
      for (const b of buckets) {
        if (b.length && interleaved.length < targetCount) interleaved.push(b.shift());
      }
    }

    const breakdown = {};
    for (const t of interleaved) breakdown[t.task_type] = (breakdown[t.task_type] || 0) + 1;
    return { items: interleaved, count: interleaved.length, breakdown };
  },

  async getSettings() {
    await ensureInit();
    const s = { ...dbState.settings };
    s.has_gemini_key = Boolean((s.gemini_api_key || "").trim());
    s.has_openai_key = Boolean((s.openai_api_key || "").trim());
    s.has_gist_token = Boolean((s.widget_gist_token || "").trim());
    return s;
  },

  async saveSettings(updates) {
    await ensureInit();
    dbState.settings = { ...dbState.settings, ...updates };
    saveDB();
    return this.getSettings();
  },

  async testAI(cfg) {
    await ensureInit();
    const merged = { ...dbState.settings, ...cfg };
    const { text, error } = await callDirectLLM(merged, "You are a concise health-check responder.", "Reply with exactly: OK");
    if (error) return { ok: false, error, provider: merged.ai_provider };
    return { ok: true, reply: text, provider: merged.ai_provider };
  },

  async getTopics(lang, track = "all") {
    const b = await this.bootstrap(lang);
    return { topics: track === "all" ? b.topics : b.topics.filter((t) => t.track === track) };
  },

  async getTopicDetail(id) {
    await ensureInit();
    const topic = [...seedCache.topics, ...(dbState.custom_topics || [])].find((t) => t.id === id);
    if (!topic) throw new Error("Topic not found");
    const exercises = allExercises(null)
      .filter((e) => e.topic_id === id)
      .map((e) => ({ ...e, ...(dbState.exercise_progress[e.id] || { attempts: 0, correct_count: 0 }) }));
    const chapter = (seedCache.textbook_chapters || {})[id] || null;
    const latest_writing = (dbState.writing_submissions || []).find((w) => w.task_id === `tb_write_${id}`) || null;
    const langVocab = (dbState.vocabulary || []).filter((v) => v.language_code === topic.language_code);
    const vTerms = chapter?.vocab_terms || [];
    let unit_vocab = [];
    if (vTerms.length) {
      const byLow = new Map(langVocab.map((v) => [String(v.term || "").trim().toLowerCase(), v]));
      unit_vocab = vTerms.map((t) => byLow.get(String(t).trim().toLowerCase())).filter(Boolean);
    } else {
      const lowTitle = String(topic.title || "").trim().toLowerCase();
      unit_vocab = langVocab.filter((v) => String(v.topic_tag || "").trim().toLowerCase() === lowTitle).slice(0, 16);
    }
    return { ...topic, exercises, chapter, latest_writing, unit_vocab };
  },

  async deleteTopic(id) {
    await ensureInit();
    dbState.custom_topics = (dbState.custom_topics || []).filter((t) => t.id !== id);
    dbState.custom_exercises = (dbState.custom_exercises || []).filter((e) => e.topic_id !== id);
    saveDB();
    return { ok: true };
  },

  async getPracticeQueue({ lang, topicId = "", mode = "topic", practiceMode = "", limit = 10, exclude = [] }) {
    await ensureInit();
    const excludeSet = new Set(exclude || []);
    if (mode === "weak_spots") {
      const exByIdMap = new Map(allExercises(lang).map((e) => [e.id, e]));
      const items = dbState.error_journal
        .filter((e) => e.language_code === lang && e.status === "active")
        .slice(0, limit)
        .map((er) => {
          const orig = exByIdMap.get(er.exercise_id);
          const fullTarget = orig?.target_text || er.correct_answer;
          return {
            id: er.exercise_id || `err_${er.id}`, error_id: er.id, topic_id: "weak_spots",
            topic_title: `Работа над ошибками • ${er.category}`, language_code: er.language_code,
            prompt_ru: er.prompt_ru || orig?.prompt_ru || `Исправьте фразу (было: «${er.user_answer}»)`,
            target_text: fullTarget, alternatives: orig?.alternatives || [], native_variant: orig?.native_variant || fullTarget,
            hint: `Категория: ${er.category} • Реабилитация: ${er.rehab_streak}/3`,
            explanation_ru: er.explanation_ru || orig?.explanation_ru || "", error_category: er.category,
            cloze_sentence: orig?.cloze_sentence || "", cloze_answer: orig?.cloze_answer || "",
          };
        });
      return { items, count: items.length };
    }
    const topicsById = Object.fromEntries(allTopics(lang).map((t) => [t.id, t]));
    let pool = allExercises(lang).map((e) => ({
      ...e,
      topic_title: topicsById[e.topic_id]?.title || "",
      _cc: dbState.exercise_progress[e.id]?.correct_count || 0,
    }));
    if (topicId) pool = pool.filter((e) => e.topic_id === topicId);
    else if (mode === "jku") pool = pool.filter((e) => topicsById[e.topic_id]?.track === "jku_ai");

    // Disjoint deterministic partition per practiceMode so Cloze, Builder, Typing, Dictation, Speaking never repeat sentences
    const pmode = String(practiceMode || "").toLowerCase();
    if (pmode) {
      const stable = [...pool].sort((a, b) => String(a.id).localeCompare(String(b.id)));
      if (topicId) {
        const slotMap = { cloze: 0, builder: 1, typing: 2, dictation: 3 };
        if (pmode in slotMap && stable.length >= 4) {
          const slot = slotMap[pmode];
          const bucket = stable.filter((_, i) => i % 4 === slot);
          if (bucket.length) pool = bucket;
        }
      } else {
        const slotMap = { cloze: 0, builder: 1, typing: 2, dictation: 3, speaking: 4 };
        if (pmode in slotMap && stable.length >= 5) {
          const slot = slotMap[pmode];
          const bucket = stable.filter((_, i) => i % 5 === slot);
          if (bucket.length) pool = bucket;
        }
      }
    }

    const bucketTotal = pool.length;
    let alreadyDone = 0;
    if (topicId) {
      const unfinished = pool.filter((e) => (e._cc || 0) === 0);
      if (unfinished.length > 0) {
        alreadyDone = bucketTotal - unfinished.length;
        pool = unfinished;
      }
    }

    // Prioritize unseen/unmastered exercises, shuffle within same mastery tier
    pool.sort((a, b) => (a._cc - b._cc) || (Math.random() - 0.5));
    const fresh = pool.filter((e) => !excludeSet.has(e.id));
    const items = (fresh.length ? fresh : pool).slice(0, limit);
    return { items, count: items.length, already_done: alreadyDone, bucket_total: bucketTotal || items.length };
  },

  async generateMoreExercises({ language_code, topic_id = "", topic_title = "Academic English & AI", level = "B2", count = 5, exclude_ids = [] }) {
    await ensureInit();
    const topicsById = Object.fromEntries(allTopics(language_code).map((t) => [t.id, t]));
    const tObj = topic_id ? topicsById[topic_id] : null;
    const title = tObj?.title || topic_title;
    const lvl = tObj?.level || level;
    const existingTargets = allExercises(language_code)
      .filter((e) => !topic_id || e.topic_id === topic_id)
      .slice(0, 20)
      .map((e) => `- ${e.target_text}`)
      .join("\n");

    const langName = language_code === "de" ? "German" : "English";
    const sysPrompt = `You are an expert ${langName} teacher creating ${count} fresh Russian-to-${langName} translation & cloze drills for topic "${title}" (level ${lvl}).
Do NOT repeat:\n${existingTargets}
Return STRICT JSON: {"exercises":[{"prompt_ru":"","target_text":"","alternatives":[],"native_variant":"","hint":"","explanation_ru":"","error_category":"Конструкции","cloze_sentence":"sentence with ___","cloze_answer":"removed word"}]}`;

    const { text, error } = await callDirectLLM(
      dbState.settings,
      sysPrompt,
      `Generate ${count} brand-new exercises for "${title}" (${lvl}).`,
      { expectJson: true }
    );
    const parsed = !error && text ? extractJson(text) : null;
    if (parsed?.exercises?.length) {
      const saveTopic = topic_id || (language_code === "de" ? "de_a1_start" : "jku_ai_ml");
      const created = [];
      for (let i = 0; i < parsed.exercises.length; i++) {
        const ex = parsed.exercises[i];
        if (!ex.target_text) continue;
        const item = {
          id: `ai_${Date.now().toString(36)}_${i}`,
          topic_id: saveTopic,
          topic_title: `✦ ${title}`,
          language_code,
          prompt_ru: ex.prompt_ru || "Переведите фразу",
          target_text: ex.target_text.trim(),
          alternatives: ex.alternatives || [],
          native_variant: ex.native_variant || ex.target_text,
          hint: ex.hint || "",
          explanation_ru: ex.explanation_ru || "",
          error_category: ex.error_category || "Конструкции",
          cloze_sentence: ex.cloze_sentence || "",
          cloze_answer: ex.cloze_answer || "",
          difficulty: lvl,
          is_custom: 1,
        };
        dbState.custom_exercises.push(item);
        created.push(item);
      }
      saveDB();
      return { items: created, source: "ai", count: created.length };
    }

    // Offline fallback: pick fresh unseen exercises from DB
    const fallback = await this.getPracticeQueue({ lang: language_code, mode: "mixed", limit: count, exclude: exclude_ids });
    return { items: fallback.items, source: "database", count: fallback.items.length };
  },

  async checkAnswer(payload) {
    await ensureInit();
    const res = evaluateAnswerLocal(payload);
    if (!res.is_correct && payload.use_ai_check && payload.user_answer?.trim()) {
      const { text } = await callDirectLLM(
        dbState.settings,
        `Evaluate Russian-to-${payload.language_code === "de" ? "German" : "English"} translation. Return JSON {"is_correct":bool,"score":0-100,"explanation_ru":"..."}`,
        `Prompt: ${payload.prompt_ru}\nRef: ${payload.target_text}\nStudent: ${payload.user_answer}`,
        { expectJson: true }
      );
      const ai = extractJson(text);
      if (ai?.is_correct) {
        res.is_correct = true; res.status = "correct"; res.score = Math.max(res.score, ai.score || 92);
        res.feedback_short = "AI подтвердил: ваш вариант верен!";
        if (ai.explanation_ru) payload.explanation_ru = ai.explanation_ru;
      }
    }

    if (payload.exercise_id && !String(payload.exercise_id).startsWith("err_")) {
      const p = dbState.exercise_progress[payload.exercise_id] || {
        exercise_id: payload.exercise_id, language_code: payload.language_code, attempts: 0, correct_count: 0,
        srs_reps: 0, srs_ease: 2.5, srs_interval: 0, srs_next_date: "",
      };
      p.attempts += 1;
      if (res.is_correct) {
        p.correct_count += 1;
        p.srs_reps = Math.max(1, p.srs_reps || 0);
        p.srs_interval = Math.max(1, p.srs_interval || 0);
        if (!p.srs_next_date || p.srs_next_date <= todayISO()) {
          p.srs_next_date = addDaysISO(1);
        }
      } else {
        p.srs_reps = 0;
        p.srs_interval = 0;
        p.srs_next_date = todayISO();
      }
      p.last_practiced_at = new Date().toISOString();
      dbState.exercise_progress[payload.exercise_id] = p;
    }

    let logged_error = null, rehab_result = null;
    if (!res.is_correct && payload.user_answer?.trim()) {
      const fullCorrect = (payload.full_target_text || "").trim() || res.matched_target;
      const loggedUserAns = payload.mode === "cloze"
        ? `Пропуск: «${payload.user_answer.trim()}» вместо «${payload.target_text}»`
        : payload.user_answer;
      logged_error = logErrorLocal({
        language_code: payload.language_code,
        user_answer: loggedUserAns,
        correct_answer: fullCorrect,
        category: res.inferred_category,
        prompt_ru: payload.prompt_ru,
        explanation_ru: payload.explanation_ru,
        exercise_id: payload.exercise_id,
        source: payload.mode,
      });
    } else if (res.is_correct && payload.error_id) {
      rehab_result = (await this.rehabError(payload.error_id, { is_correct: true })).item;
    }

    recordActivity(payload.language_code, { xp: res.is_correct ? 8 : 2, drills: 1, speaking: ["speaking", "shadowing"].includes(payload.mode) ? 1 : 0, minutes: 0.5 });
    saveDB();
    let remediation = null;
    if (!res.is_correct) {
      const origEx = allExercises(payload.language_code).find((e) => e.id === payload.exercise_id);
      remediation = suggestRemediation({
        category: res.inferred_category,
        targetText: (payload.full_target_text || "").trim() || res.matched_target,
        topicId: origEx?.topic_id || "",
        languageCode: payload.language_code,
        missingVocab: res.missing_vocab || [],
      });
    }
    const finalExplanation = (!res.is_correct && res.dynamic_explanation_ru) ? res.dynamic_explanation_ru : payload.explanation_ru;
    return { ...res, logged_error, rehab_result, remediation, explanation_ru: finalExplanation };
  },

  async getVocab({ lang, filter = "all", tag = "", q = "" }) {
    await ensureInit();
    const today = todayISO();
    const newLimit = Math.max(1, Number(dbState.settings.daily_new_words_limit || 50));
    const all = dbState.vocabulary.filter((v) => v.language_code === lang);
    const tagMap = {};
    for (const v of all) tagMap[v.topic_tag] = (tagMap[v.topic_tag] || 0) + 1;
    const tags = Object.entries(tagMap).map(([t, count]) => ({ tag: t, count })).sort((a, b) => b.count - a.count);

    const introducedToday = all.filter((v) => v.repetitions <= 1 && v.last_reviewed_at && v.last_reviewed_at.startsWith(today)).length;
    const quotaLeft = Math.max(0, newLimit - introducedToday);

    const byTag = tag ? all.filter((v) => v.topic_tag === tag) : all;
    let items = byTag;
    if (filter === "due") {
      const revs = byTag.filter((v) => (v.repetitions > 0 && v.next_review_date <= today) || (v.repetitions === 0 && v.last_reviewed_at));
      const unseen = byTag.filter((v) => v.repetitions === 0 && !v.last_reviewed_at).slice(0, quotaLeft);
      items = [...revs, ...unseen];
    } else if (filter === "mastered") {
      items = byTag.filter((v) => v.repetitions >= 2);
    }

    if (q) {
      const ql = q.toLowerCase();
      items = items.filter((v) => v.term.toLowerCase().includes(ql) || v.translation_ru.toLowerCase().includes(ql) || v.topic_tag.toLowerCase().includes(ql));
    }

    const totalDueRevs = all.filter((v) => (v.repetitions > 0 && v.next_review_date <= today) || (v.repetitions === 0 && v.last_reviewed_at)).length;
    const totalUnseen = all.filter((v) => v.repetitions === 0 && !v.last_reviewed_at).length;
    const dueCount = totalDueRevs + Math.min(totalUnseen, quotaLeft);
    return { items, tags, due_count: dueCount, daily_new_limit: newLimit };
  },

  async generateVocab({ language_code, topic, level = "B2", count = 15 }) {
    await ensureInit();
    const langName = language_code === "de" ? "German" : "English";
    const cnt = Math.max(5, Math.min(25, Number(count || 15)));
    const sysPrompt = `You are an expert ${langName} vocabulary coach for a Russian-speaking AI university student.
Generate exactly ${cnt} useful ${langName} words, collocations, or academic terms for topic: "${topic}" at CEFR level ${level}.
Return STRICT JSON: {"vocabulary":[{"term":"","translation_ru":"","ipa":"","part_of_speech":"noun","gender":"","example_target":"","example_ru":""}]}`;
    const { text, error } = await callDirectLLM(
      dbState.settings,
      sysPrompt,
      `Create ${cnt} ${langName} flashcards for topic: ${topic} (level ${level}).`,
      { expectJson: true }
    );
    if (error || !text) throw new Error(error === "missing_gemini_key" ? "Подключите Gemini API ключ в Настройках для генерации слов" : (error || "Ошибка AI"));
    const parsed = extractJson(text);
    const list = parsed?.vocabulary || [];
    if (!list.length) throw new Error("AI не вернул список слов — попробуйте другую формулировку темы");

    let added = 0;
    for (const v of list) {
      if (!v.term || !v.translation_ru) continue;
      const exists = dbState.vocabulary.some((x) => x.language_code === language_code && x.term.toLowerCase() === v.term.trim().toLowerCase());
      if (!exists) {
        dbState.vocabulary.unshift({
          id: nextId(),
          language_code,
          term: v.term.trim(),
          translation_ru: v.translation_ru.trim(),
          ipa: v.ipa || "",
          part_of_speech: v.part_of_speech || "",
          gender: v.gender || "",
          example_target: v.example_target || "",
          example_ru: v.example_ru || "",
          topic_tag: topic.trim(),
          level,
          is_custom: 1,
          repetitions: 0,
          ease_factor: 2.5,
          interval_days: 0,
          next_review_date: todayISO(),
          last_reviewed_at: null,
        });
        added++;
      }
    }
    saveDB();
    return { ok: true, added, total_generated: list.length, topic };
  },

  async addVocab(payload) {
    await ensureInit();
    const existing = dbState.vocabulary.find((v) => v.language_code === payload.language_code && v.term.toLowerCase() === payload.term.trim().toLowerCase());
    if (existing) {
      Object.assign(existing, { translation_ru: payload.translation_ru, topic_tag: payload.topic_tag || existing.topic_tag, example_target: payload.example_target || existing.example_target });
      saveDB();
      return { item: existing };
    }
    const item = {
      id: nextId(), ...payload, term: payload.term.trim(), translation_ru: payload.translation_ru.trim(),
      is_custom: 1, repetitions: 0, ease_factor: 2.5, interval_days: 0, next_review_date: todayISO(),
    };
    dbState.vocabulary.unshift(item);
    saveDB();
    return { item };
  },

  async deleteVocab(id) {
    await ensureInit();
    dbState.vocabulary = dbState.vocabulary.filter((v) => v.id !== id);
    saveDB();
    return { ok: true };
  },

  async reviewVocab(id, quality) {
    await ensureInit();
    const item = dbState.vocabulary.find((v) => v.id === id);
    if (!item) throw new Error("Word not found");
    const q = ({ 1: 1, 2: 3, 3: 4, 4: 5 })[quality] || 4;
    const prevInt = Number(item.interval_days || 0);
    if (quality <= 1) {
      item.repetitions = 0;
      item.interval_days = prevInt >= 30 ? 7 : prevInt >= 14 ? 3 : prevInt >= 7 ? 2 : 1;
    } else if (quality === 2) {
      item.repetitions = Math.max(1, Number(item.repetitions || 0));
      item.interval_days = prevInt >= 30 ? 7 : prevInt >= 14 ? 4 : prevInt >= 7 ? 3 : 2;
    } else if (quality >= 5) {
      // "Уже знаю — пропустить": immediately schedule 60 days ahead (or 120d if already >= 60d)
      item.interval_days = prevInt >= 60 ? 120 : 60;
      item.repetitions = Math.max(4, Number(item.repetitions || 0) + 1);
    } else {
      // Error-free ladder: 7 -> 14 -> 30 -> 60 -> 120 -> 180 days
      if (prevInt < 7) item.interval_days = 7;
      else if (prevInt < 14) item.interval_days = 14;
      else if (prevInt < 30) item.interval_days = 30;
      else if (prevInt < 60) item.interval_days = 60;
      else if (prevInt < 120) item.interval_days = 120;
      else item.interval_days = Math.min(180, prevInt + 60);
      item.repetitions = Number(item.repetitions || 0) + 1;
    }
    item.ease_factor = Math.max(1.3, Math.round((Number(item.ease_factor || 2.5) + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))) * 100) / 100);
    item.next_review_date = addDaysISO(item.interval_days);
    item.last_reviewed_at = new Date().toISOString();
    recordActivity(item.language_code, { xp: quality >= 3 ? 5 : 2, words: 1, minutes: 0.35 });
    saveDB();
    return { item };
  },

  async getErrors(lang, status = "active") {
    await ensureInit();
    const all = dbState.error_journal.filter((e) => e.language_code === lang);
    const items = status === "all" ? all : all.filter((e) => e.status === status);
    const exById = new Map(allExercises(lang).map((e) => [e.id, e]));
    const map = {};
    const sampleByCat = {};
    for (const e of all.filter((x) => x.status === "active")) {
      map[e.category] = (map[e.category] || 0) + e.mistake_count;
      if (!sampleByCat[e.category]) sampleByCat[e.category] = e;
    }
    const breakdown = Object.entries(map)
      .map(([category, count]) => {
        const s = sampleByCat[category];
        const orig = exById.get(s?.exercise_id);
        return {
          category,
          count,
          remediation: suggestRemediation({
            category,
            targetText: s?.correct_answer || "",
            topicId: orig?.topic_id || "",
            languageCode: lang,
          }),
        };
      })
      .sort((a, b) => b.count - a.count);
    return { items, breakdown };
  },

  async rehabError(id, payload) {
    await ensureInit();
    const e = dbState.error_journal.find((x) => x.id === id);
    if (!e) return { item: null };
    if (payload.resolve) { e.status = "resolved"; e.rehab_streak = 3; }
    else if (payload.is_correct) {
      if (e.last_rehab_date !== todayISO()) { e.rehab_streak += 1; e.last_rehab_date = todayISO(); }
      if (e.rehab_streak >= 3) e.status = "resolved";
    } else { e.rehab_streak = 0; e.status = "active"; }
    saveDB();
    return { item: e };
  },

  async deleteError(id) {
    await ensureInit();
    dbState.error_journal = dbState.error_journal.filter((x) => x.id !== id);
    saveDB();
    return { ok: true };
  },

  async createChatSession({ language_code, scenario_id, level }) {
    await ensureInit();
    const sc = seedCache.scenarios.find((s) => s.id === scenario_id) || seedCache.scenarios[0];
    const sid = nextId();
    const session = { id: sid, language_code, scenario_id: sc.id, scenario_title: sc.title, level: level || sc.default_level };
    const opening = { id: nextId(), role: "assistant", content: sc.opening, translation_ru: sc.opening_ru, feedback: { hint_for_next_turn: sc.starter_hint || "" } };
    dbState.chat_sessions.unshift(session);
    dbState.chat_messages[sid] = [opening];
    saveDB();
    return { session, messages: [opening], scenario: sc };
  },

  async sendChatMessage(sid, content) {
    await ensureInit();
    const sess = dbState.chat_sessions.find((s) => s.id === sid);
    const sc = seedCache.scenarios.find((s) => s.id === sess?.scenario_id) || seedCache.scenarios[0];
    const hist = dbState.chat_messages[sid] || [];
    const langName = sess.language_code === "de" ? "German" : "English";

    const sysPrompt = `You are a friendly ${langName} tutor. Scenario: ${sc.title} (${sc.context}). Student level: ${sess.level}, native: Russian.
Return STRICT JSON: {"reply":"...","reply_translation_ru":"...","feedback":{"score":88,"has_errors":false,"corrections":[{"wrong":"","correct":"","category":"Грамматика","explanation_ru":""}],"native_alternative":"...","praise_ru":"...","suggested_vocab":[{"term":"","translation_ru":""}]},"hint_for_next_turn":"..."}`;
    const convo = hist.slice(-8).map((m) => `${m.role === "assistant" ? "Tutor" : "Student"}: ${m.content}`).join("\n");
    const { text, error } = await callDirectLLM(dbState.settings, sysPrompt, `${convo}\nStudent: ${content}`, { expectJson: true });
    let aiRes = !error && text ? extractJson(text) : null;

    if (!aiRes?.reply) {
      const corrs = [];
      for (const [pat, w, c, cat, tip] of COMMON_EN_PATTERNS) {
        if (pat.test(content)) corrs.push({ wrong: w, correct: c, category: cat, explanation_ru: tip });
      }
      const turns = sc.fallback_turns || [];
      const uCount = hist.filter((m) => m.role === "user").length;
      const chosen = turns[uCount % Math.max(1, turns.length)] || { reply: "Interesting point! Could you tell me more?", translation_ru: "Интересная мысль! Расскажете подробнее?", hint: "", vocab: [] };
      aiRes = {
        reply: chosen.reply, reply_translation_ru: chosen.translation_ru, hint_for_next_turn: chosen.hint || "",
        feedback: {
          score: Math.max(70, 95 - corrs.length * 10), has_errors: corrs.length > 0, corrections: corrs,
          native_alternative: content, praise_ru: corrs.length ? "Хорошая мысль! Ниже — пара правок." : "Отличная реплика!",
          suggested_vocab: chosen.vocab || [],
        },
      };
    }

    const uMsg = { id: nextId(), role: "user", content, feedback: aiRes.feedback || {} };
    const aMsg = { id: nextId(), role: "assistant", content: aiRes.reply, translation_ru: aiRes.reply_translation_ru || "", feedback: { hint_for_next_turn: aiRes.hint_for_next_turn || "", suggested_vocab: aiRes.feedback?.suggested_vocab || [] } };
    hist.push(uMsg, aMsg);
    dbState.chat_messages[sid] = hist;
    for (const c of aiRes.feedback?.corrections || []) {
      if (c.wrong && c.correct) logErrorLocal({ language_code: sess.language_code, user_answer: c.wrong, correct_answer: c.correct, category: c.category || "Грамматика", prompt_ru: `Диалог: ${sess.scenario_title}`, explanation_ru: c.explanation_ru || "", source: "chat" });
    }
    recordActivity(sess.language_code, { xp: 10, speaking: 1, minutes: 1.0 });
    saveDB();
    return { user_message: uMsg, assistant_message: aMsg };
  },

  async extractPdf({ pdf_base64, page_from = 1, page_to = 0 }) {
    const b64 = (pdf_base64 || "").includes(",") ? pdf_base64.split(",")[1] : pdf_base64;
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    const pdfjs = await loadPdfJs();
    const doc = await pdfjs.getDocument({ data: bytes }).promise;
    const total = doc.numPages;
    const pf = Math.max(1, Number(page_from || 1));
    const pt = (!page_to || page_to > total) ? total : Math.max(pf, Number(page_to));
    const chunks = [];
    for (let p = pf; p <= pt; p++) {
      const page = await doc.getPage(p);
      const tc = await page.getTextContent();
      const txt = tc.items.map((it) => it.str).join(" ").replace(/\s+/g, " ").trim();
      if (txt) chunks.push(`--- Слайд ${p} ---\n${txt}`);
    }
    const text = chunks.join("\n\n");
    return { ok: true, engine: "pdfjs_browser", page_count: total, extracted_from: pf, extracted_to: pt, text, char_count: text.length, is_likely_scan: text.length < 60 };
  },

  async importNotes({ language_code, title, track = "jku_ai", level = "Uni", category = "JKU • PDF / Конспекты", notes = "", pdf_base64 = "" }) {
    await ensureInit();
    const cleanB64 = (pdf_base64 || "").includes(",") ? pdf_base64.split(",")[1] : (pdf_base64 || "");
    const langName = language_code === "de" ? "German" : "English";
    const sysPrompt = `You are a university language coach. Target: ${langName}, native: Russian, level: ${level}. Return STRICT JSON: {"summary_md":"...","vocabulary":[{"term":"","translation_ru":"","ipa":"","part_of_speech":"noun","example_target":"","example_ru":""}],"exercises":[{"prompt_ru":"","target_text":"","alternatives":[],"native_variant":"","hint":"","explanation_ru":"","error_category":"Лексика"}]}. Produce 8-12 vocab items and 6-8 exercises.`;
    const { text, error } = await callDirectLLM(
      dbState.settings, sysPrompt, `Topic: ${title}\n\nNotes:\n${notes.slice(0, 12000)}`,
      { expectJson: true, pdfBase64: cleanB64 }
    );
    let gen = !error && text ? extractJson(text) : null;

    if (!gen || (!gen.vocabulary?.length && !gen.exercises?.length)) {
      const vocab = [], exercises = [];
      for (const ln of notes.split(/\r?\n/).map((x) => x.trim()).filter(Boolean)) {
        const m = ln.match(/^([^;\t|—–-]{2,80}?)\s*(?:\s[-—–]\s|[;\t|])\s*(.{2,200})$/);
        if (m) {
          const left = m[1].trim(), right = m[2].trim();
          const [term, trans] = /[а-яА-ЯёЁ]/.test(left) && !/[а-яА-ЯёЁ]/.test(right) ? [right, left] : [left, right];
          if (term.split(/\s+/).length >= 5) exercises.push({ prompt_ru: trans, target_text: term, alternatives: [], native_variant: term, hint: term.split(/\s+/).slice(0, 2).join(" "), explanation_ru: `Из «${title}»`, error_category: "Лексика" });
          else { vocab.push({ term, translation_ru: trans, topic_tag: title, level }); exercises.push({ prompt_ru: `Переведите: ${trans}`, target_text: term, alternatives: [], native_variant: term, hint: term.slice(0, 3), explanation_ru: `Из «${title}»`, error_category: "Лексика" }); }
        } else {
          const clean = ln.replace(/^[■▪•\-*0-9.)\s]+/, "");
          const dm = clean.match(/^([A-Za-z][A-Za-z0-9\s\-/()]{2,42}):\s+(.{8,180})$/);
          if (dm && vocab.length < 12) {
            vocab.push({ term: dm[1].trim(), translation_ru: dm[2].trim(), example_target: `${dm[1].trim()}: ${dm[2].trim()}`, topic_tag: title, level });
            exercises.push({ prompt_ru: `Определение «${dm[1].trim()}» (диктант/закрепление)`, target_text: `${dm[1].trim()}: ${dm[2].trim()}`, alternatives: [dm[2].trim()], native_variant: dm[2].trim(), hint: dm[1].trim(), explanation_ru: "Из слайдов PDF.", error_category: "Лексика" });
          }
        }
      }
      gen = { summary_md: `Материал **«${title}»** обработан локально.`, vocabulary: vocab, exercises };
    }

    const topicId = `custom_${Date.now().toString(36)}`;
    dbState.custom_topics.push({
      id: topicId, language_code, track, level, category, title,
      subtitle: `Загруженный материал (${gen.exercises?.length || 0} упр., ${gen.vocabulary?.length || 0} слов)`,
      icon: "sparkles", theory_md: gen.summary_md || "", key_patterns: [], sort_order: 99, is_custom: 1,
    });
    for (const v of gen.vocabulary || []) {
      if (v.term) await this.addVocab({ language_code, ...v, topic_tag: title, level });
    }
    (gen.exercises || []).forEach((ex, i) => {
      if (ex.target_text) dbState.custom_exercises.push({ id: `${topicId}_ex_${i + 1}`, topic_id: topicId, language_code, ...ex, is_custom: 1 });
    });
    saveDB();
    return { ok: true, topic_id: topicId, title, vocab_added: gen.vocabulary?.length || 0, exercises_added: gen.exercises?.length || 0 };
  },

  async getWritingTasks(lang) {
    await ensureInit();
    const subs = dbState.writing_submissions.filter((w) => w.language_code === lang);
    const best = {};
    for (const s of subs) best[s.task_id] = Math.max(best[s.task_id] || 0, s.overall_score || 0);
    return {
      tasks: seedCache.writing_tasks.filter((t) => t.language_code === lang).map((t) => ({ ...t, best_score: best[t.id] || 0 })),
      phrasebank: seedCache.academic_phrasebank[lang] || seedCache.academic_phrasebank.en,
      submissions: subs,
    };
  },

  async evaluateWriting({ language_code, task_id, custom_topic = "", text, tier, min_words, max_words, min_sentences, min_paragraphs, target_phrases, register, level, title }) {
    await ensureInit();
    const isTbWriting = String(task_id || "").startsWith("tb_write_");
    let task = seedCache.writing_tasks.find((t) => t.id === task_id);
    if (!task && isTbWriting) {
      const tbTid = task_id.slice("tb_write_".length);
      const chWt = ((seedCache.textbook_chapters || {})[tbTid] || {}).writing_task;
      if (chWt) task = { id: task_id, stage: chWt.tier || 1, ...chWt };
    }
    if (!task) {
      task = {
        id: task_id,
        title: custom_topic || title || "Writing Practice",
        stage: Number(tier || 3),
        tier: Number(tier || 3),
        level: level || "B2",
        min_words: Number(min_words || 60),
        max_words: Number(max_words || 220),
        min_sentences: Number(min_sentences || 3),
        min_paragraphs: Number(min_paragraphs || 1),
        target_phrases: target_phrases || [],
        register: register || "neutral",
      };
    }

    const cleaned = text.trim();
    const words = cleaned.match(/[A-Za-zÄÖÜäöüß0-9'-]+/g) || [];
    const wc = words.length;
    const paras = cleaned.split(/\n\s*\n+/).filter((p) => p.trim());
    const rawSents = cleaned.split(/(?<=[.!?])\s+|\n+/).filter((s) => s.trim().length > 2);
    const sentCount = rawSents.length || (wc >= 3 ? 1 : 0);
    const avgLen = Math.round((wc / Math.max(1, sentCount)) * 10) / 10;
    const lexDiv = Math.round((new Set(words.map((w) => w.toLowerCase()).filter((w) => w.length > 2)).size / Math.max(1, wc)) * 100);
    const low = cleaned.toLowerCase();
    const connPool = language_code === "de" ? DE_ACADEMIC_CONNECTORS : EN_ACADEMIC_CONNECTORS;
    const conns = connPool.filter((c) => new RegExp(`\\b${c.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\b`, "i").test(low));
    const hedg = language_code === "en" ? EN_HEDGING_WORDS.filter((h) => new RegExp(`\\b${h}\\b`, "i").test(low)) : [];

    const effTier = Number(task.tier || (task.min_words <= 45 ? 1 : task.min_words <= 65 ? 2 : task.min_words <= 125 ? 3 : 5));
    const effMinSents = Number(task.min_sentences || (task.min_words < 50 ? 1 : 3));
    const effMinParas = Number(task.min_paragraphs || (task.min_words >= 130 ? 2 : 1));
    const effRegister = String(task.register || (task.min_words >= 80 && !task.tier ? "academic" : "neutral")).toLowerCase();
    const isAcademic = effRegister === "academic";
    const tPhrases = (task.target_phrases || []).map((p) => String(p).trim()).filter(Boolean);
    const usedTargets = tPhrases.filter((tp) => new RegExp(`(?:^|\\W)${tp.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(?:$|\\W)`, "i").test(low));

    const issues = [];
    if (language_code === "en") {
      if (isAcademic) {
        for (const [pat, label, tip, cat] of INFORMAL_RULES) {
          const m = cleaned.match(pat);
          if (m) issues.push({ wrong: m[0], correct: label, category: cat, explanation_ru: tip });
        }
      }
      for (const [pat, w, c, cat, tip] of COMMON_EN_PATTERNS) {
        if (pat.test(cleaned)) issues.push({ wrong: w, correct: c, category: cat, explanation_ru: tip });
      }
      if (wc >= 5 && !/[.!?]$/.test(cleaned)) {
        issues.push({
          wrong: cleaned.slice(-20),
          correct: `${cleaned.slice(-20)}.`,
          category: "Пунктуация",
          explanation_ru: "Не забывайте завершать предложение точкой, вопросительным или восклицательным знаком.",
        });
      }
    }

    const metrics = {
      word_count: wc,
      sentence_count: sentCount,
      paragraph_count: paras.length,
      avg_sentence_len: avgLen,
      lexical_diversity: lexDiv,
      connectors_used: conns,
      hedging_used: hedg,
      target_phrases_used: usedTargets,
      target_phrases_total: tPhrases.length,
    };

    let sScore = wc === 0 ? 0 : wc < task.min_words ? Math.max(35, Math.round((wc / Math.max(1, task.min_words)) * 85)) : 92;
    if (sentCount < effMinSents) sScore = Math.max(45, sScore - 12);
    if (effMinParas >= 2 && paras.length < effMinParas) sScore = Math.max(55, sScore - 14);
    else if (paras.length >= effMinParas && wc >= task.min_words) sScore = Math.min(100, sScore + 6);

    const cScore =
      effTier <= 2
        ? Math.min(100, 64 + Math.min(30, usedTargets.length * 12) + conns.length * 8)
        : Math.min(100, 56 + conns.length * 11 + Math.min(18, usedTargets.length * 6));
    const infCount = issues.filter((i) => i.category === "Академический стиль").length;
    const stScore = isAcademic
      ? Math.max(35, Math.min(100, 72 + Math.min(16, hedg.length * 6) + (lexDiv >= 55 ? 8 : 0) + Math.min(10, usedTargets.length * 4) - infCount * 9))
      : Math.max(35, Math.min(100, 74 + Math.min(18, usedTargets.length * 6) + (lexDiv >= 55 ? 8 : 0)));
    const gScore = Math.max(40, Math.min(98, 94 - issues.filter((i) => i.category !== "Академический стиль").length * 11));
    const overall = Math.round((sScore + cScore + stScore + gScore) / 4);

    const estCefr =
      effTier === 1 ? (overall >= 84 ? "A2" : "A1+")
      : effTier === 2 ? (overall >= 85 ? "B1+" : "B1")
      : effTier === 3 ? (overall >= 86 ? "B2+" : "B2")
      : effTier === 6 ? (overall >= 90 ? "C2" : overall >= 80 ? "C1+" : "C1")
      : overall >= 88 ? "C1" : overall >= 78 ? "B2+" : "B2";

    let evaluation = {
      overall_score: overall,
      estimated_cefr: estCefr,
      rubric: { structure: sScore, cohesion: cScore, academic_style: stScore, grammar: gScore },
      metrics,
      strengths_ru: [
        wc >= task.min_words ? `Отличный объём для этой ступени: ${wc} слов (цель: ${task.min_words}–${task.max_words}).` : "",
        usedTargets.length ? `Использованы конструкции главы (${usedTargets.length}/${tPhrases.length}): ${usedTargets.slice(0, 5).join(", ")}.` : "",
        effMinParas >= 2 && paras.length >= effMinParas ? `Хорошая разбивка на абзацы (${paras.length} абз.).` : "",
        conns.length >= 2 ? `Использованы связки: ${conns.slice(0, 5).join(", ")}.` : "",
        isAcademic && hedg.length ? `Есть академический hedging: ${hedg.slice(0, 4).join(", ")}.` : "",
      ].filter(Boolean),
      improvements_ru: [
        wc < task.min_words ? `Допиши ещё хотя бы ${task.min_words - wc} слов до цели ступени (${task.min_words}–${task.max_words}).` : "",
        !usedTargets.length && tPhrases.length ? `Попробуй вплести 2–3 опорные фразы из главы: ${tPhrases.slice(0, 4).join(", ")}.` : "",
        sentCount < effMinSents ? `Напиши минимум ${effMinSents} законченных предложений (сейчас: ${sentCount}).` : "",
        effMinParas >= 2 && paras.length < effMinParas ? `Раздели текст на ${effMinParas} абзаца пустой строкой (Enter × 2).` : "",
        effTier >= 3 && conns.length < 2 ? "Добавьте логические связки (however, whereas, consequently, furthermore)." : "",
        issues.length ? "Исправь отмеченные ниже неточности." : "",
      ].filter(Boolean),
      corrections: issues,
      upgraded_excerpt: task.model_example || "",
      ai_mode: "offline_academic",
    };

    const llmMinWords = task.min_words <= 45 ? 6 : 12;
    if (wc >= llmMinWords) {
      const regHint =
        effRegister === "everyday"
          ? "Everyday level: natural contractions are fine; focus on natural phrasing and chapter grammar."
          : isAcademic
          ? "Academic level: evaluate formal register, cohesion, hedging, and precision."
          : "Clear neutral/professional style.";
      const { text: aiRaw, error } = await callDirectLLM(
        dbState.settings,
        `You are an Oxford/JKU writing tutor coaching a Russian speaker on level ${task.level}. ${regHint} Target words: ${task.min_words}-${task.max_words}. Return STRICT JSON: {"overall_score":85,"estimated_cefr":"${task.level}","rubric":{"structure":85,"cohesion":82,"academic_style":80,"grammar":88},"strengths_ru":["..."],"improvements_ru":["..."],"corrections":[{"wrong":"","correct":"","category":"Грамматика","explanation_ru":""}],"upgraded_excerpt":"Natural ${task.level} rewrite of student text"}`,
        `Topic: ${custom_topic || task.title}\nTarget phrases: ${tPhrases.join(", ")}\n\n${cleaned.slice(0, 7000)}`,
        { expectJson: true }
      );
      const parsed = !error && aiRaw ? extractJson(aiRaw) : null;
      if (parsed?.overall_score) evaluation = { ...parsed, metrics, ai_mode: dbState.settings.ai_provider };
    }

    const sub = {
      id: nextId(),
      language_code,
      task_id: task.id,
      task_title: custom_topic || task.title,
      stage: task.stage || effTier,
      level: task.level,
      text_content: cleaned,
      word_count: wc,
      overall_score: evaluation.overall_score,
      rubric: evaluation.rubric,
      feedback: evaluation,
      created_at: new Date().toISOString(),
    };
    dbState.writing_submissions.unshift(sub);
    recordActivity(language_code, {
      xp: Math.max(15, Math.min(40, Math.round(wc / (isTbWriting ? 4 : 6)))),
      drills: isTbWriting ? 3 : 1,
      minutes: Math.max(2, Math.round(wc / 20)),
    });
    saveDB();
    return { submission_id: sub.id, evaluation };
  },

  async deleteWritingSubmission(id) {
    await ensureInit();
    dbState.writing_submissions = dbState.writing_submissions.filter((w) => w.id !== id);
    saveDB();
    return { ok: true };
  },

  async getSrsWarmup({ lang, limit = 7, includeRecent = false }) {
    await ensureInit();
    const today = todayISO();
    const shuffle = (arr) => {
      const a = [...arr];
      for (let i = a.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [a[i], a[j]] = [a[j], a[i]];
      }
      return a;
    };
    const allV = dbState.vocabulary.filter((v) => v.language_code === lang);
    const topicsById = Object.fromEntries(allTopics(lang).map((t) => [t.id, t]));
    const allE = allExercises(lang).map((e) => ({
      ...e,
      topic_title: topicsById[e.topic_id]?.title || "Учебник",
      ...(dbState.exercise_progress[e.id] || { correct_count: 0, srs_reps: 0, srs_interval: 0, srs_next_date: "" }),
    }));

    const dueV = allV.filter((v) => (v.repetitions > 0 && v.next_review_date <= today) || (v.repetitions === 0 && v.last_reviewed_at));
    const dueE = allE.filter((e) => (e.correct_count || 0) > 0 && e.srs_next_date && e.srs_next_date <= today);
    const dueCount = dueV.length + dueE.length;

    const studiedV = allV.filter((v) => v.repetitions > 0 || v.last_reviewed_at);
    const studiedE = allE.filter((e) => (e.correct_count || 0) > 0);
    const studiedTotal = studiedV.length + studiedE.length;

    const chosenV = [...dueV];
    const chosenE = [...dueE];
    if (includeRecent && chosenV.length + chosenE.length < limit) {
      const dvIds = new Set(chosenV.map((x) => x.id));
      const deIds = new Set(chosenE.map((x) => x.id));
      chosenV.push(...shuffle(studiedV.filter((x) => !dvIds.has(x.id))));
      chosenE.push(...shuffle(studiedE.filter((x) => !deIds.has(x.id))));
    }

    const items = [];
    for (const v of chosenV) {
      const distrs = shuffle(allV.filter((x) => x.id !== v.id && x.translation_ru !== v.translation_ru).map((x) => x.translation_ru)).slice(0, 3);
      const options = shuffle([{ label: v.translation_ru, is_correct: true }, ...distrs.map((d) => ({ label: d, is_correct: false }))]);
      items.push({
        kind: "vocab", id: v.id, language_code: lang, front: v.term, back: v.translation_ru,
        example_en: v.example_target || "", example_ru: v.example_ru || "",
        tag: v.topic_tag || "Словарь", level: v.level || "B1",
        interval_days: v.interval_days || 0, repetitions: v.repetitions || 0, options,
      });
    }
    for (const e of chosenE) {
      const distrs = shuffle(allE.filter((x) => x.id !== e.id && x.prompt_ru !== e.prompt_ru).map((x) => x.prompt_ru)).slice(0, 3);
      const options = shuffle([{ label: e.prompt_ru, is_correct: true }, ...distrs.map((d) => ({ label: d, is_correct: false }))]);
      items.push({
        kind: "exercise", id: e.id, language_code: lang, front: e.target_text, back: e.prompt_ru,
        example_en: e.explanation_ru || e.hint || "", example_ru: "",
        tag: e.topic_title || "Учебник", level: e.difficulty || "B1",
        interval_days: e.srs_interval || 0, repetitions: e.srs_reps || 0, options,
      });
    }
    return { items: shuffle(items).slice(0, limit), due_count: dueCount, studied_total: studiedTotal };
  },

  async reviewSrsItem({ kind = "vocab", id, quality = 3, language_code = "en" }) {
    await ensureInit();
    if (kind !== "exercise") {
      return this.reviewVocab(id, quality);
    }
    const qMap = { 1: 1, 2: 3, 3: 4, 4: 5 };
    const q = qMap[quality] || 4;
    const p = dbState.exercise_progress[id] || {
      exercise_id: id, language_code, attempts: 0, correct_count: 0,
      srs_reps: 0, srs_ease: 2.5, srs_interval: 0, srs_next_date: "",
    };
    let reps = p.srs_reps || 0, ef = p.srs_ease || 2.5, interval = p.srs_interval || 0;
    if (q < 3) { reps = 0; interval = 0; }
    else {
      if (reps === 0) interval = quality === 4 ? 4 : 1;
      else if (reps === 1) interval = quality === 3 ? 4 : (quality === 2 ? 2 : 7);
      else interval = Math.max(1, Math.round(interval * ef * (quality === 2 ? 1.2 : quality === 4 ? 1.3 : 1.0)));
      reps += 1;
    }
    ef = Math.max(1.3, ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)));
    p.attempts = (p.attempts || 0) + 1;
    if (quality >= 3) p.correct_count = (p.correct_count || 0) + 1;
    p.srs_reps = reps;
    p.srs_ease = Math.round(ef * 100) / 100;
    p.srs_interval = interval;
    p.srs_next_date = addDaysISO(interval);
    p.last_practiced_at = new Date().toISOString();
    dbState.exercise_progress[id] = p;
    recordActivity(p.language_code || language_code, { xp: quality >= 3 ? 5 : 2, drills: 1, minutes: 0.35 });
    saveDB();
    return { ok: true, item: p };
  },

  async logActivity({ language_code = "en", xp = 0, drills = 0, words = 0, speaking = 0, minutes = 0 }) {
    await ensureInit();
    recordActivity(language_code, {
      xp: Math.max(0, Number(xp || 0)),
      drills: Math.max(0, Number(drills || 0)),
      words: Math.max(0, Number(words || 0)),
      speaking: Math.max(0, Number(speaking || 0)),
      minutes: Math.max(0, Number(minutes || 0)),
    });
    const boot = await this.bootstrap(language_code);
    return { ok: true, streak: boot.streak, today: boot.today, goal_progress: boot.goal_progress };
  },

  async exportBackup() {
    await ensureInit();
    const excluded = new Set(["gemini_api_key", "openai_api_key", "widget_gist_token", "widget_gist_id", "tts_voice_en", "tts_voice_de", "tts_accent_en", "tts_accent_de", "theme"]);
    const safeSettings = {};
    for (const [k, v] of Object.entries(dbState.settings || {})) {
      if (excluded.has(k) || k.includes("api_key") || k.includes("token")) continue;
      safeSettings[k] = v;
    }
    const exercise_progress = Object.entries(dbState.exercise_progress || {}).map(([eid, p]) => ({
      exercise_id: eid,
      ...p,
    }));
    const vocab_progress = (dbState.vocabulary || []).filter(
      (v) => v.is_custom === 1 || Boolean(v.last_reviewed_at) || Number(v.repetitions || 0) > 0 || Number(v.interval_days || 0) > 0
    );
    const daily_activity = Object.entries(dbState.daily_activity || {}).map(([key, d]) => {
      const m = key.match(/^(\d{4}-\d{2}-\d{2})_([a-z]+)$/);
      const ad = d.activity_date || (m ? m[1] : "");
      const lc = d.language_code || (m ? m[2] : "en");
      return { activity_date: ad, language_code: lc, ...d };
    }).filter((d) => d.activity_date);

    return {
      schema_version: 2,
      exported_at: new Date().toISOString(),
      settings: safeSettings,
      custom_topics: dbState.custom_topics || [],
      custom_exercises: dbState.custom_exercises || [],
      exercise_progress,
      vocab_progress,
      error_journal: dbState.error_journal || [],
      daily_activity,
      writing_submissions: (dbState.writing_submissions || []).slice(0, 120),
    };
  },

  async importBackup(data = {}) {
    await ensureInit();
    let merged_vocab = 0;
    let merged_exercises = 0;
    let merged_days = 0;
    let merged_writing = 0;
    let merged_errors = 0;
    let merged_topics = 0;
    let merged_settings = 0;

    // 1. Custom Topics & Exercises
    for (const t of data.custom_topics || []) {
      if (!t.id) continue;
      if (!(dbState.custom_topics || []).some((x) => x.id === t.id)) {
        const kp = Array.isArray(t.key_patterns) ? t.key_patterns : JSON.parse(t.key_patterns_json || "[]");
        dbState.custom_topics.push({ ...t, key_patterns: kp, is_custom: 1 });
        merged_topics++;
      }
    }
    for (const ex of data.custom_exercises || []) {
      if (!ex.id) continue;
      if (!(dbState.custom_exercises || []).some((x) => x.id === ex.id)) {
        const alts = Array.isArray(ex.alternatives) ? ex.alternatives : JSON.parse(ex.alternatives_json || "[]");
        dbState.custom_exercises.push({ ...ex, alternatives: alts, is_custom: 1 });
      }
    }

    // 2. Daily Activity (monotonic MAX, keyed by `${activity_date}_${language_code}`)
    for (const d of data.daily_activity || []) {
      const lc = d.language_code || "en";
      const ad = d.activity_date || "";
      if (!ad) continue;
      const key = `${ad}_${lc}`;
      const cur = dbState.daily_activity[key];
      const remMin = Number(d.minutes_spent != null ? d.minutes_spent : (d.minutes_studied || 0));
      const next = {
        activity_date: ad,
        language_code: lc,
        xp: Math.max(Number(cur?.xp || 0), Number(d.xp || 0)),
        drills_completed: Math.max(Number(cur?.drills_completed || 0), Number(d.drills_completed || 0)),
        words_reviewed: Math.max(Number(cur?.words_reviewed || 0), Number(d.words_reviewed || 0)),
        speaking_turns: Math.max(Number(cur?.speaking_turns || 0), Number(d.speaking_turns || 0)),
        minutes_spent: Math.max(Number(cur?.minutes_spent || 0), remMin),
      };
      if (
        !cur ||
        next.xp !== Number(cur.xp || 0) ||
        next.drills_completed !== Number(cur.drills_completed || 0) ||
        next.words_reviewed !== Number(cur.words_reviewed || 0) ||
        next.speaking_turns !== Number(cur.speaking_turns || 0) ||
        Math.round(next.minutes_spent * 10) !== Math.round(Number(cur.minutes_spent || 0) * 10)
      ) {
        dbState.daily_activity[key] = next;
        merged_days++;
      }
    }

    // 3. Exercise Progress (monotonic MAX + newest SRS)
    const rawEp = data.exercise_progress || [];
    const epList = Array.isArray(rawEp) ? rawEp : Object.entries(rawEp).map(([eid, v]) => ({ exercise_id: eid, ...v }));
    for (const ep of epList) {
      const eid = (ep.exercise_id || "").trim();
      if (!eid) continue;
      const cur = dbState.exercise_progress[eid];
      const rAtt = Number(ep.attempts || 0);
      const rCor = Number(ep.correct_count || 0);
      const rTs = String(ep.last_practiced_at || "");
      if (!cur) {
        dbState.exercise_progress[eid] = {
          language_code: ep.language_code || "en",
          attempts: rAtt,
          correct_count: rCor,
          last_practiced_at: rTs || null,
          srs_reps: Number(ep.srs_reps || 0),
          srs_ease: Number(ep.srs_ease || 2.5),
          srs_interval: Number(ep.srs_interval || 0),
          srs_next_date: String(ep.srs_next_date || ""),
        };
        merged_exercises++;
      } else {
        const lTs = String(cur.last_practiced_at || "");
        const nAtt = Math.max(Number(cur.attempts || 0), rAtt);
        const nCor = Math.max(Number(cur.correct_count || 0), rCor);
        const useRem = rTs > lTs || (!cur.srs_next_date && Boolean(ep.srs_next_date));
        const nReps = useRem ? Number(ep.srs_reps || 0) : Number(cur.srs_reps || 0);
        const nEase = useRem ? Number(ep.srs_ease || 2.5) : Number(cur.srs_ease || 2.5);
        const nInt = useRem ? Number(ep.srs_interval || 0) : Number(cur.srs_interval || 0);
        const nNext = useRem ? String(ep.srs_next_date || "") : String(cur.srs_next_date || "");
        if (nAtt !== Number(cur.attempts || 0) || nCor !== Number(cur.correct_count || 0) || nInt !== Number(cur.srs_interval || 0) || nNext !== String(cur.srs_next_date || "")) {
          dbState.exercise_progress[eid] = {
            ...cur,
            attempts: nAtt,
            correct_count: nCor,
            last_practiced_at: rTs > lTs ? rTs : cur.last_practiced_at,
            srs_reps: nReps,
            srs_ease: nEase,
            srs_interval: nInt,
            srs_next_date: nNext,
          };
          merged_exercises++;
        }
      }
    }

    // 4. Vocabulary & SRS Progress
    const vList = data.vocab_progress != null ? data.vocab_progress : (data.vocabulary || []);
    for (const v of vList) {
      const term = (v.term || "").trim();
      if (!term) continue;
      const lc = v.language_code || "en";
      const cur = dbState.vocabulary.find((x) => x.language_code === lc && x.term.toLowerCase() === term.toLowerCase());
      const rTs = String(v.last_reviewed_at || "");
      if (!cur) {
        dbState.vocabulary.push({
          ...v,
          id: nextId(),
          language_code: lc,
          term,
          is_custom: v.is_custom != null ? v.is_custom : 1,
          repetitions: Number(v.repetitions || 0),
          ease_factor: Number(v.ease_factor || 2.5),
          interval_days: Number(v.interval_days || 0),
          next_review_date: v.next_review_date || todayISO(),
          last_reviewed_at: rTs || null,
        });
        merged_vocab++;
      } else {
        const lTs = String(cur.last_reviewed_at || "");
        const remRev = Boolean(rTs) || Number(v.repetitions || 0) > 0 || Number(v.interval_days || 0) > 0;
        const locRev = Boolean(lTs) || Number(cur.repetitions || 0) > 0 || Number(cur.interval_days || 0) > 0;
        if (remRev && (rTs > lTs || !locRev)) {
          cur.repetitions = Number(v.repetitions || 0);
          cur.ease_factor = Number(v.ease_factor || 2.5);
          cur.interval_days = Number(v.interval_days || 0);
          cur.next_review_date = v.next_review_date || cur.next_review_date;
          cur.last_reviewed_at = rTs || cur.last_reviewed_at;
          merged_vocab++;
        }
      }
    }

    // 5. Writing Submissions
    const wsSigs = new Set((dbState.writing_submissions || []).map((w) => `${w.task_id}::${String(w.text_content || "").trim().slice(0, 120)}`));
    for (const ws of data.writing_submissions || []) {
      const tid = (ws.task_id || "").trim();
      const txt = (ws.text_content || "").trim();
      if (!tid || !txt) continue;
      const sig = `${tid}::${txt.slice(0, 120)}`;
      if (wsSigs.has(sig)) continue;
      wsSigs.add(sig);
      dbState.writing_submissions.push({
        id: nextId(),
        language_code: ws.language_code || "en",
        task_id: tid,
        task_title: ws.task_title || "",
        stage: Number(ws.stage || 1),
        level: ws.level || "B2",
        text_content: txt,
        word_count: Number(ws.word_count || 0),
        overall_score: Number(ws.overall_score || 0),
        rubric: ws.rubric || JSON.parse(ws.rubric_json || "{}"),
        feedback: ws.feedback || JSON.parse(ws.feedback_json || "{}"),
        created_at: ws.created_at || new Date().toISOString(),
      });
      merged_writing++;
    }
    dbState.writing_submissions.sort((a, b) => String(b.created_at || "").localeCompare(String(a.created_at || "")));

    // 6. Error Journal
    for (const err of data.error_journal || []) {
      const ca = (err.correct_answer || "").trim();
      if (!ca) continue;
      const lc = err.language_code || "en";
      const cur = dbState.error_journal.find((x) => x.language_code === lc && x.correct_answer.toLowerCase() === ca.toLowerCase());
      const rTs = String(err.updated_at || "");
      if (!cur) {
        dbState.error_journal.push({ ...err, id: nextId(), language_code: lc, correct_answer: ca });
        merged_errors++;
      } else if (rTs > String(cur.updated_at || "")) {
        cur.mistake_count = Math.max(Number(cur.mistake_count || 1), Number(err.mistake_count || 1));
        cur.rehab_streak = Number(err.rehab_streak || 0);
        cur.status = err.status || cur.status;
        cur.last_rehab_date = err.last_rehab_date || cur.last_rehab_date;
        cur.updated_at = rTs;
        merged_errors++;
      }
    }

    // 7. Settings (deep-merge textbook_progress_json + goals; never touch local API keys/tokens/voices)
    const remS = data.settings || {};
    if (remS.textbook_progress_json) {
      let locTp = {};
      let remTp = {};
      try { locTp = JSON.parse(dbState.settings.textbook_progress_json || "{}") || {}; } catch (_) {}
      try { remTp = JSON.parse(remS.textbook_progress_json || "{}") || {}; } catch (_) {}
      let tpChanged = false;
      for (const [k, rv] of Object.entries(remTp)) {
        if (!rv || typeof rv !== "object") continue;
        const lv = locTp[k];
        if (!lv || typeof lv !== "object") {
          locTp[k] = { ...rv };
          tpChanged = true;
        } else if (k.startsWith("__loc_")) {
          if (Number(rv.updatedAt || 0) > Number(lv.updatedAt || 0)) {
            locTp[k] = { ...rv };
            tpChanged = true;
          }
        } else {
          const nv = { ...lv };
          for (const bk of ["theory_read", "examples_seen", "reading_done", "listening_done", "quiz_passed", "writing_done", "vocab_studied"]) {
            if (rv[bk] && !nv[bk]) { nv[bk] = true; tpChanged = true; }
          }
          for (const nk of ["quiz_score", "writing_best_score"]) {
            if (Number(rv[nk] || 0) > Number(nv[nk] || 0)) { nv[nk] = Number(rv[nk] || 0); tpChanged = true; }
          }
          locTp[k] = nv;
        }
      }
      if (tpChanged) {
        dbState.settings.textbook_progress_json = JSON.stringify(locTp);
        merged_settings++;
      }
    }
    if (remS.level_exams_json) {
      let locEx = {};
      let remEx = {};
      try { locEx = JSON.parse(dbState.settings.level_exams_json || "{}") || {}; } catch (_) {}
      try { remEx = JSON.parse(remS.level_exams_json || "{}") || {}; } catch (_) {}
      let exChanged = false;
      for (const [eid, rv] of Object.entries(remEx)) {
        if (!rv || typeof rv !== "object") continue;
        const lv = locEx[eid];
        if (!lv || Number(rv.best_pct || 0) > Number(lv.best_pct || 0) || (rv.passed && !lv.passed)) {
          locEx[eid] = {
            ...(lv || {}),
            ...rv,
            passed: Boolean(lv?.passed || rv.passed),
            best_pct: Math.max(Number(lv?.best_pct || 0), Number(rv.best_pct || 0)),
            attempts: Math.max(Number(lv?.attempts || 0), Number(rv.attempts || 0)),
          };
          exChanged = true;
        }
      }
      if (exChanged) {
        dbState.settings.level_exams_json = JSON.stringify(locEx);
        merged_settings++;
      }
    }
    for (const gk of ["goal_title", "goal_target_level", "goal_deadline", "daily_quest_target", "goal_target_hours", "goal_target_words", "goal_target_topics", "goal_target_drills", "brand_name", "user_name"]) {
      if (remS[gk] != null && String(remS[gk]).trim() !== "" && dbState.settings[gk] !== String(remS[gk])) {
        dbState.settings[gk] = String(remS[gk]);
        merged_settings++;
      }
    }

    saveDB();
    const changes = merged_vocab + merged_exercises + merged_days + merged_writing + merged_errors + merged_topics + merged_settings;
    return { ok: true, changes, imported_vocab: merged_vocab, merged_exercises, merged_days, merged_writing, merged_errors, merged_topics, merged_settings };
  },
};
