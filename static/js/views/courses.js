import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { LEVEL_EXAMS_CONFIG, loadLevelExamResults, mountLevelExam } from "../level_exam.js";
import { playDialogueSequence, speakText, stopSpeaking } from "../speech.js";
import { getWordStatusBadge, mountUnitQuizlet } from "../unit_quizlet.js";
import { syncWidgetToGist } from "../widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function fmtInline(txt = "") {
  return escapeHtml(txt)
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/\*([^*]+)\*/g, "<em>$1</em>");
}

function renderSimpleMarkdown(md = "") {
  const lines = String(md || "").split("\n");
  let html = "";
  let inList = false;
  for (const raw of lines) {
    const line = raw.trim();
    if (!line) {
      if (inList) { html += "</ul>"; inList = false; }
      continue;
    }
    if (line.startsWith("### ")) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<h3>${fmtInline(line.slice(4))}</h3>`;
    } else if (/^[-*]\s+/.test(line) || /^\d+\.\s+/.test(line)) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += `<li>${fmtInline(line.replace(/^([-*]|\d+\.)\s+/, ""))}</li>`;
    } else {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<p>${fmtInline(line)}</p>`;
    }
  }
  if (inList) html += "</ul>";
  return html;
}

function isAbstractFormula(pat = "") {
  return /\b(Subject|Verb|Object|Aux|Noun|Clause|V1|V2|V3|V-ing|sth|sb|vs|Stative)\b|[+=<>]|\(\+s\)/i.test(pat);
}

function renderChapterPrepVocab(topic) {
  const exs = topic.exercises || [];
  if (!exs.length) return "";
  const seen = new Set();
  const prepItems = [];
  for (const ex of exs) {
    const ans = (ex.cloze_answer || "").trim();
    if (!ans) continue;
    const key = ans.toLowerCase();
    if (seen.has(key)) continue;
    seen.add(key);
    prepItems.push({
      ans,
      hint: ex.hint || ex.explanation_ru || "",
      en: ex.target_text || "",
      ru: ex.prompt_ru || "",
    });
  }
  if (!prepItems.length) return "";
  return `
    <section class="card tb-section">
      <div class="section-title" style="margin-bottom:6px;">
        <span>📚 Слова, предлоги и формы этой главы (перед проверкой)</span>
        <span class="pill green">${prepItems.length} шт.</span>
      </div>
      <p style="margin:0 0 12px; font-size:13px; color:var(--text-secondary);">
        Именно эти слова, предлоги и конструкции встретятся в «Проверке» и упражнениях главы — пробегитесь по ним заранее, чтобы не было сюрпризов.
      </p>
      <div class="grid-2" style="gap:9px;">
        ${prepItems
          .map(
            (p, idx) => `
          <div style="padding:10px 12px; border-radius:13px; background:var(--bg-canvas); border:1px solid var(--border-hairline); display:flex; flex-direction:column; gap:4px;">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
              <strong style="font-size:14.5px; color:var(--accent);">${escapeHtml(p.ans)}</strong>
              <div style="display:flex; gap:4px;">
                <button type="button" class="chip-btn" data-say-prep="${idx}" style="padding:2px 7px; font-size:11.5px;">🔊</button>
                <button type="button" class="chip-btn" data-save-prep="${idx}" style="padding:2px 7px; font-size:11.5px; color:var(--accent);">+ SRS</button>
              </div>
            </div>
            <div style="font-size:12.5px; color:var(--text-primary); line-height:1.35;">${highlightPhrase(p.en, p.ans)}</div>
            <div style="font-size:12px; color:var(--text-secondary);">${escapeHtml(p.ru)}</div>
            ${p.hint ? `<div style="font-size:11.5px; color:var(--text-tertiary);">💡 ${escapeHtml(p.hint)}</div>` : ""}
          </div>`
          )
          .join("")}
      </div>
    </section>`;
}

function renderKeyPatternsSection(topic, ch) {
  const pats = topic.key_patterns || [];
  if (!pats.length) return "";
  const formulaPats = pats.filter(isAbstractFormula);
  const phrasePats = pats.filter((p) => !isAbstractFormula(p));

  return `
    ${
      phrasePats.length
        ? `<section class="card tb-section">
            <div class="tb-section-label">Ключевые выражения главы (нажмите, чтобы сохранить в словарь)</div>
            <div style="display:flex; flex-wrap:wrap; gap:8px;">
              ${phrasePats
                .map((p) => `<button type="button" class="chip-btn tb-pattern-chip" data-save-pattern="${escapeHtml(p)}">+ ${escapeHtml(p)}</button>`)
                .join("")}
            </div>
          </section>`
        : ""
    }
    ${
      formulaPats.length
        ? `<section class="card tb-section">
            <div class="tb-section-label">📌 Шпаргалка по формулам главы</div>
            <div style="display:flex; flex-wrap:wrap; gap:8px;">
              ${formulaPats
                .map((p) => `<span class="pill blue" style="font-family:var(--font-mono); font-size:12.5px; padding:6px 11px;">${escapeHtml(p)}</span>`)
                .join("")}
            </div>
          </section>`
        : ""
    }`;
}

function highlightPhrase(sentence = "", highlight = "") {
  const safe = escapeHtml(sentence);
  if (!highlight) return safe;
  // Support ellipsis highlights like "had accepted ... would be living"
  const parts = String(highlight).split("...").map((p) => p.trim()).filter(Boolean);
  let out = safe;
  for (const part of parts) {
    const escaped = escapeHtml(part).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    out = out.replace(new RegExp(`(${escaped})`, "i"), '<mark class="tb-mark">$1</mark>');
  }
  return out;
}

function renderClickableReadingText(text = "", ctxIdx = 0) {
  return String(text || "")
    .split(/([A-Za-zÄÖÜäöüß'-]+)/)
    .map((tok) => {
      if (/^[A-Za-zÄÖÜäöüß'-]{2,}$/.test(tok)) {
        return `<span class="tb-click-word" data-cw="${escapeHtml(tok)}" data-cw-ctx="${ctxIdx}">${escapeHtml(tok)}</span>`;
      }
      return escapeHtml(tok);
    })
    .join("");
}

export const STEP_LABELS = {
  theory: "Теория",
  vocab: "Слова",
  examples: "Примеры",
  reading: "Чтение",
  listening: "Аудирование",
  quiz: "Проверка",
  practice: "Практика",
  writing: "Письмо",
};

const VALID_STEPS = new Set(["theory", "vocab", "examples", "reading", "listening", "quiz", "practice", "writing"]);

const WRITING_LADDER_TIERS = [
  { tier: 1, short: "1. Фраза → 1 предл." },
  { tier: 2, short: "2. 2–4 предложения" },
  { tier: 3, short: "3. Целый абзац" },
  { tier: 4, short: "4. 2 абзаца (C1)" },
  { tier: 5, short: "5. 2–3 абзаца" },
  { tier: 6, short: "6. Эссе C2 (3–4 абз.)" },
];

function countWords(text = "") {
  const m = String(text).trim().match(/[A-Za-zÄÖÜäöüß0-9'-]+/g);
  return m ? m.length : 0;
}

function countSentences(text = "") {
  const cleaned = String(text).trim();
  if (!cleaned) return 0;
  const parts = cleaned.split(/(?<=[.!?])\s+|\n+/).filter((s) => s.trim().length > 2);
  return parts.length || (countWords(cleaned) >= 3 ? 1 : 0);
}

function countParagraphs(text = "") {
  const cleaned = String(text).trim();
  if (!cleaned) return 0;
  return cleaned.split(/\n\s*\n+/).filter((p) => p.trim()).length;
}

function isTargetPhraseUsed(text = "", phrase = "") {
  const cleanP = String(phrase || "").trim().toLowerCase();
  if (!cleanP || !text) return false;
  const escaped = cleanP.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  return new RegExp(`(?:^|\\W)${escaped}(?:$|\\W)`, "i").test(String(text).toLowerCase());
}

function buildFallbackWritingTask(topic, ch) {
  const phrases = (topic.key_patterns || []).filter((p) => !isAbstractFormula(p));
  const exHighlights = (ch?.examples || []).map((e) => e.highlight).filter(Boolean);
  const targets = [...new Set([...phrases, ...exHighlights])].slice(0, 6);
  return {
    tier: 3,
    stage_label: "Ступень 3 · Полный абзац по теме главы",
    level: topic.level || "B2",
    title: `Свой связный текст по теме «${topic.title}»`,
    prompt_ru: `Напиши 1–2 связных абзаца (70–140 слов), применяя ключевую лексику и конструкции из главы «${topic.title}».`,
    min_words: 70,
    max_words: 140,
    min_sentences: 4,
    min_paragraphs: 1,
    target_phrases: targets,
    outline_steps: [
      "1. Введи главную мысль в первом предложении.",
      "2. Раскрой тему на конкретном примере из учёбы или жизни.",
      "3. Сделай короткий вывод, используя 2–3 опорные фразы главы.",
    ],
    phrase_warmups: [],
    register: "neutral",
    model_example: "",
  };
}

function renderWritingRubricBar(label, score) {
  const val = Number(score || 0);
  const color = val >= 85 ? "var(--green)" : val >= 70 ? "var(--accent)" : "var(--orange)";
  return `
    <div>
      <div style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:4px;">
        <strong>${escapeHtml(label)}</strong>
        <span style="font-variant-numeric:tabular-nums; color:var(--text-secondary);">${val} / 100</span>
      </div>
      <div class="progress-track">
        <div class="progress-fill" style="width:${val}%; background:${color};"></div>
      </div>
    </div>`;
}

function renderTbWritingEval(ev, wt) {
  if (!ev) return "";
  const rub = ev.rubric || {};
  const m = ev.metrics || {};
  const corrs = ev.corrections || [];
  const usedTargets = m.target_phrases_used || [];
  const isAcademic = wt.register === "academic";
  return `
    <section class="card tb-section" id="tb-writing-eval-box" style="border-color:var(--border-strong);">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:14px;">
        <div>
          <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
            <strong style="font-size:18px;">Разбор твоего текста</strong>
            <span class="pill ${ev.overall_score >= 82 ? "green" : ev.overall_score >= 68 ? "blue" : "orange"}">Оценка: ${ev.overall_score} / 100</span>
            <span class="pill purple">Уровень: ${escapeHtml(ev.estimated_cefr || wt.level || "B2")}</span>
          </div>
          <div style="font-size:12.5px; color:var(--text-secondary); margin-top:4px;">
            Слов: ${m.word_count || 0} · Предложений: ${m.sentence_count || 0} · Абзацев: ${m.paragraph_count || 0}${m.target_phrases_total ? ` · Конструкций главы: ${usedTargets.length}/${m.target_phrases_total}` : ""}
          </div>
        </div>
        <span class="pill ${ev.ai_mode === "gemini" ? "green" : "blue"}">
          ${ev.ai_mode === "gemini" ? "✦ Gemini AI Разбор" : "⚡ Встроенный анализатор"}
        </span>
      </div>

      <div class="grid-2" style="gap:12px; margin-bottom:14px;">
        ${renderWritingRubricBar("Объём и структура", rub.structure)}
        ${renderWritingRubricBar("Связность и конструкции", rub.cohesion)}
        ${renderWritingRubricBar(isAcademic ? "Академический стиль" : "Стиль и лексика", rub.academic_style)}
        ${renderWritingRubricBar("Грамматика и точность", rub.grammar)}
      </div>

      <div class="grid-2" style="gap:12px;">
        <div style="padding:12px 14px; border-radius:14px; background:var(--green-soft);">
          <strong style="color:var(--green); display:block; margin-bottom:5px; font-size:13.5px;">Что получилось хорошо</strong>
          <ul style="margin:0; padding-left:17px; font-size:13px; display:flex; flex-direction:column; gap:4px;">
            ${(ev.strengths_ru?.length ? ev.strengths_ru : ["Отличный шаг вперёд — продолжай практиковать письмо в каждой главе!"])
              .map((s) => `<li>${escapeHtml(s)}</li>`)
              .join("")}
          </ul>
        </div>
        <div style="padding:12px 14px; border-radius:14px; background:var(--accent-soft);">
          <strong style="color:var(--accent); display:block; margin-bottom:5px; font-size:13.5px;">Как усилить текст</strong>
          <ul style="margin:0; padding-left:17px; font-size:13px; display:flex; flex-direction:column; gap:4px;">
            ${(ev.improvements_ru?.length ? ev.improvements_ru : ["Попробуй переходить к следующей ступени и добавлять больше деталей и связок."])
              .map((s) => `<li>${escapeHtml(s)}</li>`)
              .join("")}
          </ul>
        </div>
      </div>

      ${
        corrs.length
          ? `<div style="margin-top:14px;">
              <strong style="display:block; margin-bottom:8px; font-size:14px;">Точечные правки (${corrs.length})</strong>
              <div style="display:flex; flex-direction:column; gap:7px;">
                ${corrs
                  .map(
                    (c) => `
                  <div style="padding:10px 13px; border-radius:12px; background:var(--bg-canvas); border:1px solid var(--border-hairline); font-size:13px;">
                    <div>
                      <span class="diff-wrong">${escapeHtml(c.wrong)}</span>
                      <span style="margin:0 6px; color:var(--text-tertiary);">→</span>
                      <span class="diff-expected">${escapeHtml(c.correct)}</span>
                      <span class="pill" style="margin-left:6px; font-size:11px;">${escapeHtml(c.category || "Стиль")}</span>
                    </div>
                    ${c.explanation_ru ? `<div style="color:var(--text-secondary); margin-top:4px;">${escapeHtml(c.explanation_ru)}</div>` : ""}
                  </div>`
                  )
                  .join("")}
              </div>
            </div>`
          : ""
      }

      ${
        ev.upgraded_excerpt
          ? `<div style="margin-top:14px; padding:14px 16px; border-radius:14px; background:linear-gradient(135deg, var(--indigo-soft), var(--purple-soft)); border:1px solid var(--border-strong);">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:6px; flex-wrap:wrap;">
                <strong style="font-size:14px;">✦ Образец / как звучит ещё естественнее (${escapeHtml(wt.level || "B2–C1")})</strong>
                <button type="button" class="chip-btn" id="tb-say-upgraded">🔊 Озвучить</button>
              </div>
              <div style="font-size:14px; line-height:1.58; white-space:pre-line;">${escapeHtml(ev.upgraded_excerpt)}</div>
            </div>`
          : ""
      }
    </section>`;
}

function loadTextbookProgress(settings) {
  try {
    return JSON.parse(settings?.textbook_progress_json || "{}") || {};
  } catch (_) {
    return {};
  }
}

export function readTextbookBookmark(lang = "en", settings = null) {
  let localBm = null;
  try {
    const raw = localStorage.getItem(`pavlingo_tb_loc_${lang}`);
    if (raw) localBm = JSON.parse(raw);
  } catch (_) {}

  let settingsBm = null;
  if (settings) {
    const prog = loadTextbookProgress(settings);
    const candidate = prog[`__loc_${lang}`];
    if (candidate && typeof candidate === "object") settingsBm = candidate;
  }

  let chosen = localBm || settingsBm || null;
  if (localBm && settingsBm) {
    const tLocal = Date.parse(localBm.updatedAt || "") || 0;
    const tSet = Date.parse(settingsBm.updatedAt || "") || 0;
    chosen = tSet > tLocal ? settingsBm : localBm;
  }
  if (!chosen || !chosen.topicId) return null;
  return {
    topicId: String(chosen.topicId),
    step: VALID_STEPS.has(chosen.step) ? chosen.step : "theory",
    active: Boolean(chosen.active),
    updatedAt: chosen.updatedAt || "",
  };
}

function saveTextbookBookmark(lang, settings, bookmark) {
  const clean = bookmark && bookmark.topicId
    ? {
        topicId: String(bookmark.topicId),
        step: VALID_STEPS.has(bookmark.step) ? bookmark.step : "theory",
        active: Boolean(bookmark.active),
        updatedAt: new Date().toISOString(),
      }
    : null;

  try {
    if (clean) localStorage.setItem(`pavlingo_tb_loc_${lang}`, JSON.stringify(clean));
    else localStorage.removeItem(`pavlingo_tb_loc_${lang}`);
  } catch (_) {}

  if (settings) {
    const cur = loadTextbookProgress(settings);
    if (clean) cur[`__loc_${lang}`] = clean;
    else delete cur[`__loc_${lang}`];
    const json = JSON.stringify(cur);
    settings.textbook_progress_json = json;
    api.saveSettings({ textbook_progress_json: json }).catch(() => {});
  }
}

async function saveTopicStepProgress(settings, topicId, patch) {
  const cur = loadTextbookProgress(settings);
  cur[topicId] = { ...(cur[topicId] || {}), ...patch, updated_at: new Date().toISOString() };
  const json = JSON.stringify(cur);
  settings.textbook_progress_json = json;
  await api.saveSettings({ textbook_progress_json: json });
  return cur;
}

const QUIZ_DISTRACTOR_FAMILIES = [
  ["do", "does", "did", "is", "are", "was", "were", "have", "has", "had"],
  ["in", "on", "at", "to", "for", "with", "of", "by", "from", "into", "over", "about"],
  ["a", "an", "the", "this", "that", "some", "any"],
  ["must", "should", "might", "could", "would", "can", "cannot", "need", "will"],
  ["which", "that", "who", "whose", "where", "when", "whether", "what"],
  ["although", "despite", "whereas", "however", "moreover", "since", "unless", "until", "because"],
  ["always", "usually", "rarely", "never", "just", "already", "yet", "still"],
];

function matchCasing(word, template) {
  if (!word) return word;
  if (template && /^[A-ZÄÖÜ]/.test(template)) {
    return word[0].toUpperCase() + word.slice(1);
  }
  return word.toLowerCase();
}

function buildSmartQuizDistractors(answer, chapterPool = []) {
  const clean = String(answer || "").trim();
  const low = clean.toLowerCase();
  const out = [];
  const add = (w) => {
    const c = matchCasing(String(w || "").trim(), clean);
    if (!c || c.toLowerCase() === low || out.some((x) => x.toLowerCase() === c.toLowerCase())) return;
    out.push(c);
  };

  // 1) Grammatical family distractors (auxiliaries, prepositions, modals, connectors, etc.)
  for (const fam of QUIZ_DISTRACTOR_FAMILIES) {
    if (fam.includes(low)) {
      const shuffled = [...fam].filter((x) => x !== low).sort(() => Math.random() - 0.5);
      for (const cand of shuffled) {
        add(cand);
        if (out.length >= 3) break;
      }
    }
  }

  // 2) Morphological verb/form distractors (-s, -ed, -ing, to + V1)
  if (out.length < 3 && /^[a-z]+$/i.test(low) && low.length >= 4) {
    if (low.endsWith("ing")) {
      const stem = low.slice(0, -3);
      add(stem);
      add(stem + "ed");
      add("to " + stem);
    } else if (low.endsWith("ed")) {
      const stem = low.endsWith("ied") ? low.slice(0, -3) + "y" : low.slice(0, -2);
      add(stem);
      add(stem + "ing");
      add(stem + "s");
    } else if (low.endsWith("s") && !low.endsWith("ss") && !low.endsWith("us")) {
      const stem = low.endsWith("ies") ? low.slice(0, -3) + "y" : low.slice(0, -1);
      add(stem);
      add(stem + "ed");
      add(stem + "ing");
    } else {
      add(low + "s");
      add(low + "ed");
      add(low + "ing");
    }
  }

  // 3) Same-chapter cloze answers as semantic/contextual distractors
  const poolShuffled = [...chapterPool].sort(() => Math.random() - 0.5);
  for (const cand of poolShuffled) {
    if (out.length >= 3) break;
    add(cand);
  }

  // 4) Safe fallback if chapter is tiny
  for (const fb of ["does", "have", "being", "would"]) {
    if (out.length >= 3) break;
    add(fb);
  }
  return out.slice(0, 3);
}

function buildFreshQuizVariant(topic, ch, usedKeys, count = 3) {
  const candidates = [];
  const exs = [...(topic.exercises || [])].sort(() => Math.random() - 0.5);
  const allClozeAnswers = exs.map((e) => e.cloze_answer).filter(Boolean);

  // Source 1: Chapter common mistakes (trap-spotter questions)
  for (const [mIdx, cm] of (ch.common_mistakes || []).entries()) {
    if (!cm?.right || !cm?.wrong) continue;
    const key = `cm_${mIdx}`;
    if (usedKeys.has(key)) continue;
    const opts = [cm.right, cm.wrong];
    // Shuffle options cleanly
    const order = Math.random() < 0.5 ? [0, 1] : [1, 0];
    candidates.push({
      _key: key,
      question: "Найдите грамматически правильный и естественный вариант:",
      options: order.map((idx) => opts[idx]),
      correct_idx: order.indexOf(0),
      explanation: cm.why || `Правильный вариант: «${cm.right}».`,
    });
  }

  // Source 2: Unseen chapter exercises turned into 4-choice Grammar Cloze questions
  for (const ex of exs) {
    if (!ex.cloze_sentence || !ex.cloze_answer) continue;
    const key = `ex_${ex.id}`;
    if (usedKeys.has(key)) continue;
    const distractors = buildSmartQuizDistractors(ex.cloze_answer, allClozeAnswers);
    const rawOpts = [ex.cloze_answer, ...distractors];
    for (let i = rawOpts.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [rawOpts[i], rawOpts[j]] = [rawOpts[j], rawOpts[i]];
    }
    candidates.push({
      _key: key,
      question: `Выберите правильное слово для пропуска: «${ex.cloze_sentence}» (${ex.prompt_ru})`,
      options: rawOpts,
      correct_idx: rawOpts.indexOf(ex.cloze_answer),
      explanation: `${ex.explanation_ru || ex.hint || "Правильная форма по правилу главы."} Полная фраза: «${ex.target_text}».`,
    });
  }

  // Prefer mixing 1 trap-spotter + 2 cloze-choice questions when available
  const cmPool = candidates.filter((c) => c._key.startsWith("cm_"));
  const exPool = candidates.filter((c) => c._key.startsWith("ex_"));
  const picked = [];
  if (cmPool.length) picked.push(cmPool.shift());
  while (picked.length < count && exPool.length) picked.push(exPool.shift());
  while (picked.length < count && cmPool.length) picked.push(cmPool.shift());

  picked.forEach((q) => usedKeys.add(q._key));
  return picked;
}

function buildFallbackChapter(topic) {
  const exs = topic.exercises || [];
  const examples = exs.slice(0, 6).map((ex) => ({
    en: ex.native_variant || ex.target_text,
    highlight: ex.cloze_answer || "",
    ru: ex.prompt_ru,
    note: ex.explanation_ru || ex.hint || "Пример из загруженного материала.",
    register: topic.level || "Study",
  }));
  const formulas = (topic.key_patterns || []).map((p, idx) => ({
    title: `Конструкция #${idx + 1}`,
    pattern: p,
    normal: "",
    transformed: "",
    note: "",
  }));
  return {
    unit_number: topic.unit_number || null,
    part_title: topic.is_custom ? "Часть IV · Мои загруженные главы" : "Глава учебника",
    source_inspiration: topic.is_custom ? "Ваш загруженный конспект / PDF" : "Pavlingo Textbook",
    reading_minutes: 4,
    why_when: "",
    fallback_theory_md: topic.theory_md || "",
    formulas,
    examples,
    common_mistakes: [],
    academic_tip: "",
    concept_checks: [],
  };
}

export async function renderCourses(root, ctx) {
  const { data, navigate, params = {}, toast, refresh, openWordModal } = ctx;
  const lang = data.language;
  const settings = data.settings || {};
  const ttsLang = lang === "de" ? settings.tts_accent_de || "de-DE" : settings.tts_accent_en || "en-US";
  const ttsVoice = lang === "de" ? settings.tts_voice_de || "" : settings.tts_voice_en || "";
  const ttsRate = Number(settings.tts_rate || 1.0);
  const say = (txt, rate = ttsRate) => speakText(txt, { lang: ttsLang, rate, voiceName: ttsVoice });

  ctx.onCleanup(() => stopSpeaking());

  const savedBm = readTextbookBookmark(lang, settings);
  const topicExists = (id) => Boolean(id && (data.topics || []).some((t) => t.id === id));

  let activeTrack = params.track || "all";
  let selectedTopicId = null;
  let activeStep = "theory"; // theory | examples | quiz | practice

  if (params.topicId && topicExists(params.topicId)) {
    selectedTopicId = params.topicId;
    activeStep = VALID_STEPS.has(params.step)
      ? params.step
      : savedBm && savedBm.topicId === params.topicId
      ? savedBm.step
      : "theory";
    saveTextbookBookmark(lang, settings, { topicId: selectedTopicId, step: activeStep, active: true });
  } else if (!params.showToc && savedBm && savedBm.active && topicExists(savedBm.topicId)) {
    selectedTopicId = savedBm.topicId;
    activeStep = savedBm.step || "theory";
  }

  let quizAnswers = {}; // qIdx -> chosen option index
  let activeQuizQuestions = null; // null = default ch.concept_checks (Variant #1)
  let quizVariantNum = 1;
  let usedQuizKeys = new Set();
  let loadedTopic = null;
  let writingDraft = "";
  let writingWarmups = {};
  let writingEval = null;
  let writingSubmitting = false;
  let writingShowModel = false;
  let writingDraftTopicId = null;
  let quizletActiveMode = null;
  let quizletCleanup = null;
  let readingAnswers = {};
  let readingShowRu = false;
  let listeningAnswers = {};
  let listeningShowScript = false;
  let listeningShowRu = false;
  let listeningPlaying = false;
  let listeningActiveTurn = -1;
  let listeningRate = 1.0;
  let listeningDialogueCtrl = null;
  let activeExamCfg = null;
  let examCleanup = null;

  const stopListeningAudio = () => {
    if (listeningDialogueCtrl) {
      listeningDialogueCtrl.stop();
      listeningDialogueCtrl = null;
    }
    listeningPlaying = false;
    listeningActiveTurn = -1;
    stopSpeaking();
  };

  ctx.onCleanup(() => {
    stopListeningAudio();
    if (examCleanup) examCleanup();
  });

  // Ordered textbook units
  const getOrderedTopics = () =>
    [...(data.topics || [])].sort((a, b) => {
      const ua = a.unit_number ?? (a.is_custom ? 900 : 500 + (a.sort_order || 0));
      const ub = b.unit_number ?? (b.is_custom ? 900 : 500 + (b.sort_order || 0));
      return ua - ub;
    });

  function scrollTopNow() {
    window.scrollTo(0, 0);
    document.documentElement.scrollTop = 0;
    document.body.scrollTop = 0;
    requestAnimationFrame(() => {
      window.scrollTo(0, 0);
      document.documentElement.scrollTop = 0;
      document.body.scrollTop = 0;
    });
  }

  async function goStep(stepName) {
    stopListeningAudio();
    if (quizletCleanup) {
      quizletCleanup();
      quizletCleanup = null;
    }
    quizletActiveMode = null;
    activeStep = VALID_STEPS.has(stepName) ? stepName : "theory";
    if (selectedTopicId) {
      saveTextbookBookmark(lang, settings, { topicId: selectedTopicId, step: activeStep, active: true });
    }
    await draw();
    scrollTopNow();
  }

  async function openChapter(topicId, step = "theory") {
    stopListeningAudio();
    if (examCleanup) {
      examCleanup();
      examCleanup = null;
    }
    activeExamCfg = null;
    if (quizletCleanup) {
      quizletCleanup();
      quizletCleanup = null;
    }
    quizletActiveMode = null;
    selectedTopicId = topicId;
    activeStep = VALID_STEPS.has(step) ? step : "theory";
    quizAnswers = {};
    readingAnswers = {};
    readingShowRu = false;
    listeningAnswers = {};
    listeningShowScript = false;
    listeningShowRu = false;
    activeQuizQuestions = null;
    quizVariantNum = 1;
    usedQuizKeys = new Set();
    loadedTopic = null;
    writingDraftTopicId = null;
    writingDraft = "";
    writingWarmups = {};
    writingEval = null;
    writingSubmitting = false;
    writingShowModel = false;
    saveTextbookBookmark(lang, settings, { topicId: selectedTopicId, step: activeStep, active: true });
    await draw();
    scrollTopNow();
  }

  async function draw() {
    const tbProg = loadTextbookProgress(settings);
    const orderedTopics = getOrderedTopics();

    // =========================================================================
    // VIEW C: CEFR LEVEL MASTERY EXAM
    // =========================================================================
    if (activeExamCfg) {
      root.innerHTML = `<div id="tb-level-exam-stage"></div>`;
      const stage = root.querySelector("#tb-level-exam-stage");
      const matchingTopics = orderedTopics.filter((t) => activeExamCfg.levelsMatch.includes(t.level));
      if (examCleanup) examCleanup();
      examCleanup = await mountLevelExam(stage, {
        examCfg: activeExamCfg,
        topicsForLevel: matchingTopics,
        lang,
        settings,
        onExit: async () => {
          if (examCleanup) { examCleanup(); examCleanup = null; }
          activeExamCfg = null;
          await draw();
          scrollTopNow();
        },
        onOpenTopic: (tid) => openChapter(tid, "theory"),
        onStatsChanged: () => refresh({ silent: true }).catch(() => {}),
        toast,
      });
      return;
    }

    // =========================================================================
    // VIEW B: SINGLE TEXTBOOK CHAPTER (OXFORD / CAMBRIDGE FULL LESSON FLOW)
    // =========================================================================
    if (selectedTopicId) {
      if (!loadedTopic || loadedTopic.id !== selectedTopicId) {
        root.innerHTML = `<div class="loading-state"><div class="spinner"></div><p>Открываем главу учебника...</p></div>`;
        loadedTopic = await api.getTopicDetail(selectedTopicId);
      }
      const topic = loadedTopic;
      const ch = topic.chapter || buildFallbackChapter(topic);
      const wt = ch.writing_task || buildFallbackWritingTask(topic, ch);
      if (writingDraftTopicId !== topic.id) {
        writingDraftTopicId = topic.id;
        writingDraft = topic.latest_writing?.text_content || "";
        writingEval = topic.latest_writing?.feedback || null;
        writingWarmups = {};
        writingShowModel = false;
      }
      const tProg = tbProg[topic.id] || {};
      const unitVocab = topic.unit_vocab || [];
      const hasVocab = unitVocab.length > 0;
      const todayIso = new Date().toISOString().slice(0, 10);
      const learnedVocabCount = unitVocab.filter((v) => Number(v.interval_days || 0) >= 7).length;
      const dueVocabCount = unitVocab.filter((v) => !v.last_reviewed_at || (v.next_review_date || "") <= todayIso).length;
      const curQuizList = activeQuizQuestions && activeQuizQuestions.length ? activeQuizQuestions : (ch.concept_checks || []);
      const hasQuiz = curQuizList.length > 0;
      const doneExCount = (topic.exercises || []).filter((e) => (e.correct_count || 0) > 0).length;
      const totalExCount = (topic.exercises || []).length;

      // Prev / Next chapter navigation
      const curOrderIdx = orderedTopics.findIndex((t) => t.id === topic.id);
      const prevTopic = curOrderIdx > 0 ? orderedTopics[curOrderIdx - 1] : null;
      const nextTopic = curOrderIdx >= 0 && curOrderIdx < orderedTopics.length - 1 ? orderedTopics[curOrderIdx + 1] : null;

      const hasReading = Boolean(ch.reading?.paragraphs?.length);
      const hasListening = Boolean(ch.listening?.turns?.length);

      const rawSteps = [
        { id: "theory", label: "Теория", icon: "📖", done: Boolean(tProg.theory_read) },
        ...(hasVocab ? [{ id: "vocab", label: `Слова (${learnedVocabCount}/${unitVocab.length})`, icon: "🃏", done: learnedVocabCount >= unitVocab.length }] : []),
        { id: "examples", label: `Примеры (${(ch.examples || []).length})`, icon: "💬", done: Boolean(tProg.examples_seen) },
        ...(hasReading ? [{ id: "reading", label: "Чтение", icon: "📰", done: Boolean(tProg.reading_done) }] : []),
        ...(hasListening ? [{ id: "listening", label: "Аудирование", icon: "🎧", done: Boolean(tProg.listening_done) }] : []),
        ...(hasQuiz ? [{ id: "quiz", label: `Проверка (${curQuizList.length})`, icon: "✅", done: Boolean(tProg.quiz_passed) }] : []),
        { id: "practice", label: `Практика (${doneExCount}/${totalExCount})`, icon: "⌨️", done: totalExCount > 0 && doneExCount >= totalExCount },
        { id: "writing", label: `Письмо (Ст. ${wt.tier})`, icon: "✍️", done: Boolean(tProg.writing_done || topic.latest_writing) },
      ];
      const steps = rawSteps.map((s, i) => ({ ...s, num: i + 1 }));

      if (activeStep === "vocab" && !hasVocab) activeStep = "examples";
      if (activeStep === "reading" && !hasReading) activeStep = hasListening ? "listening" : hasQuiz ? "quiz" : "practice";
      if (activeStep === "listening" && !hasListening) activeStep = hasQuiz ? "quiz" : "practice";
      if (activeStep === "quiz" && !hasQuiz) activeStep = "practice";

      let stepHtml = "";

      if (activeStep === "theory") {
        stepHtml = `
          <div class="tb-article">
            ${
              ch.source_inspiration
                ? `<div class="tb-source-bar">
                    <span>📚 Методика: <strong>${escapeHtml(ch.source_inspiration)}</strong></span>
                    <span>⏱ ~${ch.reading_minutes || 4} мин чтения</span>
                  </div>`
                : ""
            }

            ${
              ch.why_when
                ? `<section class="card tb-section">
                    <div class="tb-section-label">1. Когда и зачем используется</div>
                    <p class="tb-lead">${fmtInline(ch.why_when)}</p>
                  </section>`
                : `<section class="card tb-section theory-box">
                    <div class="tb-section-label">Теория главы</div>
                    ${renderSimpleMarkdown(ch.fallback_theory_md || topic.theory_md)}
                  </section>`
            }

            ${
              (ch.formulas || []).length
                ? `<section class="card tb-section">
                    <div class="tb-section-label">2. Как строится предложение (формулы и схемы)</div>
                    <div class="tb-formula-list">
                      ${ch.formulas
                        .map(
                          (f) => `
                        <div class="tb-formula-card">
                          <div class="tb-formula-title">${escapeHtml(f.title)}</div>
                          <div class="tb-formula-pattern">${escapeHtml(f.pattern)}</div>
                          ${
                            f.normal || f.transformed
                              ? `<div class="tb-transform-grid">
                                  ${f.normal ? `<div class="tb-tr-box"><span class="tb-tr-tag">База / Сравнение</span><div>${escapeHtml(f.normal)}</div></div>` : ""}
                                  ${f.transformed ? `<div class="tb-tr-box accent"><span class="tb-tr-tag">Целевая форма</span><div><strong>${escapeHtml(f.transformed)}</strong></div></div>` : ""}
                                </div>`
                              : ""
                          }
                          ${f.note ? `<div class="tb-formula-note">💡 ${fmtInline(f.note)}</div>` : ""}
                        </div>`
                        )
                        .join("")}
                    </div>
                  </section>`
                : ""
            }

            ${
              (ch.common_mistakes || []).length
                ? `<section class="card tb-section">
                    <div class="tb-section-label">3. Типичные ошибки и ловушки (Common Mistakes)</div>
                    <div class="tb-mistakes-list">
                      ${ch.common_mistakes
                        .map(
                          (m) => `
                        <div class="tb-mistake-row">
                          <div class="tb-mistake-pair">
                            <div class="tb-wrong">❌ ${escapeHtml(m.wrong)}</div>
                            <div class="tb-right">✅ ${escapeHtml(m.right)}</div>
                          </div>
                          <div class="tb-mistake-why">${fmtInline(m.why)}</div>
                        </div>`
                        )
                        .join("")}
                    </div>
                  </section>`
                : ""
            }

            ${
              ch.academic_tip
                ? `<section class="card tb-academic-box">
                    <div class="tb-section-label" style="color:var(--indigo);">🎓 Академический и карьерный стиль (Oxford / Harvard Note)</div>
                    <p style="margin:0; font-size:14.5px; line-height:1.58;">${fmtInline(ch.academic_tip)}</p>
                  </section>`
                : ""
            }

            <div class="tb-step-footer">
              <div></div>
              <button class="btn primary lg" id="tb-go-examples">
                ${hasVocab ? `Понял теорию → 🃏 Слова главы (${unitVocab.length})` : `Понял теорию → Живые примеры (${(ch.examples || []).length})`} ${ICONS.arrowRight}
              </button>
            </div>
          </div>`;
      } else if (activeStep === "vocab" && hasVocab) {
        stepHtml = quizletActiveMode
          ? `<div class="tb-article"><div id="tb-quizlet-stage"></div></div>`
          : `
          <div class="tb-article">
            <section class="card tb-section">
              <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; flex-wrap:wrap; margin-bottom:12px;">
                <div>
                  <div style="display:flex; gap:7px; flex-wrap:wrap; align-items:center; margin-bottom:6px;">
                    <span class="pill indigo">🃏 Quizlet · Лексика главы</span>
                    <span class="pill ${learnedVocabCount >= unitVocab.length ? "green" : "blue"}">Освоено: ${learnedVocabCount} / ${unitVocab.length}</span>
                    ${dueVocabCount > 0 ? `<span class="pill orange">⏰ К повтору: ${dueVocabCount}</span>` : `<span class="pill green">✓ Все повторены</span>`}
                  </div>
                  <h2 style="margin:0 0 6px; font-size:20px; letter-spacing:-0.02em;">Слова и выражения этой главы (${unitVocab.length})</h2>
                  <p style="margin:0; font-size:13.5px; color:var(--text-secondary); line-height:1.5;">
                    Учи лексику в стиле Quizlet: выбор перевода <strong>EN → RU</strong> и <strong>RU → EN</strong>, полное написание слова и карточки. Без ошибок интервал растёт: <strong>7 дн. → 14 дн. → 30 дн. → 60 дн.</strong>, при ошибке — сокращается.
                  </p>
                </div>
              </div>

              <div class="qz-launch-bar">
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                  <button type="button" class="btn primary lg" id="tb-start-qz-learn">📖 Сначала выучить → потом упражнения</button>
                  <button type="button" class="btn secondary lg" id="tb-start-qz-mix">🚀 Сразу Quizlet-микс</button>
                </div>
                <div class="qz-mode-strip" style="margin:0;">
                  <button type="button" class="chip-btn" data-start-qz="cloze_ctx">🧩 Вставка в фразу</button>
                  <button type="button" class="chip-btn" data-start-qz="mc_en_ru">🇬🇧→🇷🇺 Выбор (EN→RU)</button>
                  <button type="button" class="chip-btn" data-start-qz="mc_ru_en">🇷🇺→🇬🇧 Выбор (RU→EN)</button>
                  <button type="button" class="chip-btn" data-start-qz="write_en">⌨️ Написать (RU→EN)</button>
                  <button type="button" class="chip-btn" data-start-qz="write_ru">✍️ Перевести (EN→RU)</button>
                  <button type="button" class="chip-btn" data-start-qz="flashcard">🃏 Карточки (Flip)</button>
                </div>
              </div>

              <div class="qz-word-list">
                ${unitVocab
                  .map((vw, i) => {
                    const st = getWordStatusBadge(vw);
                    return `
                  <div class="qz-word-row">
                    <div style="flex:1; min-width:0;">
                      <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                        <strong style="font-size:15.5px; color:var(--text-primary);">${escapeHtml(vw.term)}</strong>
                        ${vw.part_of_speech ? `<span style="font-size:11.5px; color:var(--text-tertiary);">${escapeHtml(vw.part_of_speech)}</span>` : ""}
                      </div>
                      <div style="font-size:13.5px; color:var(--accent); font-weight:600; margin-top:2px;">${escapeHtml(vw.translation_ru)}</div>
                      ${vw.example_target ? `<div style="font-size:12.5px; color:var(--text-secondary); margin-top:3px;">${escapeHtml(vw.example_target)}${vw.example_ru ? ` — <span style="opacity:0.85;">${escapeHtml(vw.example_ru)}</span>` : ""}</div>` : ""}
                    </div>
                    <div style="display:flex; align-items:center; gap:7px; flex-shrink:0; flex-wrap:wrap;">
                      <button type="button" class="chip-btn" data-say-uv="${i}" style="padding:4px 9px;">🔊</button>
                      <span class="${st.cls}" style="font-size:11.5px;">${st.text}</span>
                    </div>
                  </div>`;
                  })
                  .join("")}
              </div>
            </section>

            <div class="tb-step-footer">
              <button class="btn ghost" id="tb-vocab-back-theory">← Назад к теории</button>
              <button class="btn primary lg" id="tb-vocab-go-examples">Далее: Живые примеры (${(ch.examples || []).length}) →</button>
            </div>
          </div>`;
      } else if (activeStep === "examples") {
        stepHtml = `
          <div class="tb-article">
            <section class="card tb-section">
              <div class="section-title" style="margin-bottom:6px;">
                <span>Живые примеры в контексте</span>
                <span class="pill blue">Слушай и сохраняй в словарь</span>
              </div>
              <p style="margin:0 0 14px; font-size:13.5px; color:var(--text-secondary);">
                Прослушайте каждый пример вслух — целевая конструкция подсвечена. Понравившуюся фразу можно в 1 клик отправить в словарь (SRS).
              </p>

              <div class="tb-examples-list">
                ${(ch.examples || [])
                  .map(
                    (ex, i) => `
                  <div class="tb-example-card">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px;">
                      <div class="tb-example-en">${highlightPhrase(ex.en, ex.highlight)}</div>
                      <span class="pill">${escapeHtml(ex.register || "Example")}</span>
                    </div>
                    <div class="tb-example-ru">${escapeHtml(ex.ru)}</div>
                    ${ex.note ? `<div class="tb-example-note">💬 ${fmtInline(ex.note)}</div>` : ""}
                    <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:10px;">
                      <button type="button" class="chip-btn" data-say-ex="${i}">🔊 Слушать</button>
                      <button type="button" class="chip-btn" data-say-slow="${i}">🐢 0.75x</button>
                      <button type="button" class="chip-btn" data-save-ex="${i}" style="color:var(--accent); font-weight:700;">+ В словарь (SRS)</button>
                    </div>
                  </div>`
                  )
                  .join("")}
              </div>
            </section>

            ${renderKeyPatternsSection(topic, ch)}
            ${renderChapterPrepVocab(topic)}

            <div class="tb-step-footer">
              <button class="btn ghost" id="tb-back-theory">← Назад к теории</button>
              <button class="btn primary lg" id="tb-go-quiz-or-practice">
                ${hasReading ? `Далее: 📰 Чтение (Reading) →` : hasListening ? `Далее: 🎧 Аудирование →` : hasQuiz ? `Далее: Быстрая проверка (${ch.concept_checks.length}) →` : `Далее: Перейти к практике →`}
              </button>
            </div>
          </div>`;
      } else if (activeStep === "reading" && hasReading) {
        const rd = ch.reading;
        const rQs = rd.questions || [];
        const rAnswered = Object.keys(readingAnswers).length;
        const rCorrect = rQs.filter((q, i) => readingAnswers[i] === q.correct_idx).length;
        const rAllDone = rQs.length > 0 && rAnswered >= rQs.length;

        stepHtml = `
          <div class="tb-article">
            <section class="card tb-section">
              <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; flex-wrap:wrap; margin-bottom:10px;">
                <div>
                  <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center; margin-bottom:6px;">
                    <span class="pill indigo">${escapeHtml(rd.genre || "📰 Статья")}</span>
                    <span class="pill purple">${escapeHtml(rd.cefr || topic.level)}</span>
                    <span class="pill blue">⏱ ~${rd.reading_time_min || 2} мин</span>
                    ${tProg.reading_done ? `<span class="pill green">✓ Прочитано</span>` : ""}
                  </div>
                  <h2 style="margin:0 0 6px; font-size:21px; letter-spacing:-0.02em;">${escapeHtml(rd.title)}</h2>
                  ${rd.intro_ru ? `<p style="margin:0; font-size:13.5px; color:var(--text-secondary); line-height:1.45;">${escapeHtml(rd.intro_ru)}</p>` : ""}
                </div>
                <div style="display:flex; gap:6px; flex-wrap:wrap;">
                  <button type="button" class="chip-btn" id="tb-read-all-audio">🔊 Озвучить текст</button>
                  <button type="button" class="chip-btn" id="tb-toggle-reading-ru">${readingShowRu ? "🙈 Скрыть перевод" : "🇷🇺 Перевод абзацев"}</button>
                </div>
              </div>

              <div style="font-size:12px; color:var(--text-tertiary); margin-bottom:12px;">
                💡 Нажми на <strong>любое незнакомое слово</strong> в тексте — оно прозвучит и откроется карточка быстрого добавления в SRS-словарь.
              </div>

              <div class="tb-reading-body">
                ${(rd.paragraphs || [])
                  .map(
                    (p, pIdx) => `
                  <div class="tb-reading-para">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
                      <p class="tb-reading-en" style="margin:0;">${renderClickableReadingText(p.en, pIdx)}</p>
                      <button type="button" class="chip-btn" data-say-rpara="${pIdx}" style="padding:3px 8px; flex-shrink:0;" title="Озвучить абзац">🔊</button>
                    </div>
                    ${readingShowRu && p.ru ? `<p class="tb-reading-ru">${escapeHtml(p.ru)}</p>` : ""}
                  </div>`
                  )
                  .join("")}
              </div>

              ${
                (rd.key_words || []).length
                  ? `<div style="margin-top:16px; padding-top:14px; border-top:1px solid var(--border-hairline);">
                      <div style="font-size:12.5px; font-weight:700; color:var(--text-tertiary); text-transform:uppercase; margin-bottom:8px;">📌 Ключевые слова из текста (в 1 клик → в словарь SRS)</div>
                      <div style="display:flex; flex-wrap:wrap; gap:7px;">
                        ${rd.key_words
                          .map(
                            (kw, kwIdx) => `<button type="button" class="chip-btn" data-save-rkw="${kwIdx}"><strong>+ ${escapeHtml(kw.term)}</strong> <span style="opacity:0.75;">— ${escapeHtml(kw.ru)}</span></button>`
                          )
                          .join("")}
                      </div>
                    </div>`
                  : ""
              }
            </section>

            ${
              rQs.length
                ? `<section class="card tb-section">
                    <div class="section-title" style="margin-bottom:6px;">
                      <span>Вопросы на понимание текста (Reading Comprehension)</span>
                      <span class="pill ${rAllDone ? (rCorrect === rQs.length ? "green" : "orange") : "blue"}">
                        ${rAnswered} / ${rQs.length}${rAllDone ? ` • Верно: ${rCorrect}/${rQs.length}` : ""}
                      </span>
                    </div>
                    <div style="display:flex; flex-direction:column; gap:14px; margin-top:10px;">
                      ${rQs
                        .map((q, qIdx) => {
                          const chosen = readingAnswers[qIdx];
                          const isAns = chosen !== undefined;
                          return `
                            <div class="tb-quiz-card">
                              <div class="tb-quiz-q">${qIdx + 1}. ${escapeHtml(q.question)}</div>
                              <div class="tb-quiz-opts">
                                ${q.options
                                  .map((opt, oIdx) => {
                                    let cls = "dq-choice-btn";
                                    if (isAns) {
                                      if (oIdx === q.correct_idx) cls += " correct";
                                      else if (oIdx === chosen) cls += " wrong";
                                    }
                                    return `<button type="button" class="${cls}" data-rq-q="${qIdx}" data-rq-o="${oIdx}" ${isAns ? "disabled" : ""}><span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span><span>${escapeHtml(opt)}</span></button>`;
                                  })
                                  .join("")}
                              </div>
                              ${
                                isAns
                                  ? `<div class="tb-quiz-explain ${chosen === q.correct_idx ? "ok" : "err"}">
                                      <strong>${chosen === q.correct_idx ? "✅ Верно!" : "❌ Не совсем."}</strong> ${escapeHtml(q.explanation_ru || "")}
                                    </div>`
                                  : ""
                              }
                            </div>`;
                        })
                        .join("")}
                    </div>
                  </section>`
                : ""
            }

            <div class="tb-step-footer">
              <button class="btn ghost" id="tb-reading-back">← К примерам</button>
              <button class="btn primary lg" id="tb-reading-next">
                ${hasListening ? "Далее: 🎧 Аудирование (2 голоса) →" : hasQuiz ? "Далее: ✅ Проверка →" : "Далее: ⌨️ Практика →"}
              </button>
            </div>
          </div>`;
      } else if (activeStep === "listening" && hasListening) {
        const lst = ch.listening;
        const lQs = lst.questions || [];
        const lAnswered = Object.keys(listeningAnswers).length;
        const lCorrect = lQs.filter((q, i) => listeningAnswers[i] === q.correct_idx).length;
        const lAllDone = lQs.length > 0 && lAnswered >= lQs.length;
        const speakerById = Object.fromEntries((lst.speakers || []).map((s) => [s.id, s]));
        const curTurnObj = listeningActiveTurn >= 0 ? (lst.turns || [])[listeningActiveTurn] : null;
        const curSpeaker = curTurnObj ? speakerById[curTurnObj.speaker] : null;

        stepHtml = `
          <div class="tb-article">
            <section class="card tb-section">
              <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
                <div>
                  <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center; margin-bottom:6px;">
                    <span class="pill purple">${escapeHtml(lst.format || "🎙 Диалог")}</span>
                    <span class="pill indigo">${escapeHtml(lst.cefr || topic.level)}</span>
                    <span class="pill blue">👥 ${(lst.speakers || []).map((s) => `${s.name} (${s.accent === "en-GB" ? "UK" : s.accent === "en-US" ? "US" : s.accent || ""})`).join(" & ")}</span>
                    ${tProg.listening_done ? `<span class="pill green">✓ Пройдено</span>` : ""}
                  </div>
                  <h2 style="margin:0 0 6px; font-size:21px; letter-spacing:-0.02em;">${escapeHtml(lst.title)}</h2>
                  <p style="margin:0; font-size:13.5px; color:var(--text-secondary); line-height:1.45;">${escapeHtml(lst.context_ru || "")}</p>
                </div>
              </div>

              <!-- Multi-Voice Audio Player Card -->
              <div class="tb-listening-player">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                  <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                    <button type="button" class="btn ${listeningPlaying ? "danger" : "primary"} lg" id="tb-lst-play-btn">
                      ${listeningPlaying ? "⏹ Остановить диалог" : "▶ Слушать диалог (2 голоса)"}
                    </button>
                    <div style="display:flex; gap:5px; align-items:center;">
                      ${[0.85, 1.0, 1.15]
                        .map(
                          (spd) => `<button type="button" class="chip-btn ${listeningRate === spd ? "active" : ""}" data-lst-rate="${spd}">${spd === 0.85 ? "🐢 0.85x" : spd === 1.0 ? "1.0x" : "⚡ 1.15x"}</button>`
                        )
                        .join("")}
                    </div>
                  </div>
                  <div id="tb-lst-live-status" style="font-size:13px; font-weight:600; color:var(--accent);">
                    ${
                      listeningPlaying && curSpeaker
                        ? `🎙 Говорит ${escapeHtml(curSpeaker.name)} · реплика ${listeningActiveTurn + 1} / ${(lst.turns || []).length}`
                        : `🎧 ${(lst.turns || []).length} реплик · совет: сначала послушай без текста!`
                    }
                  </div>
                </div>

                <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:12px;">
                  <button type="button" class="btn secondary sm" id="tb-lst-toggle-script">
                    ${listeningShowScript ? "🙈 Скрыть скрипт диалога" : "📄 Показать скрипт диалога"}
                  </button>
                  ${
                    listeningShowScript
                      ? `<button type="button" class="chip-btn" id="tb-lst-toggle-ru">${listeningShowRu ? "🙈 Скрыть перевод" : "🇷🇺 Показать перевод"}</button>`
                      : ""
                  }
                </div>

                ${
                  listeningShowScript
                    ? `<div class="tb-dialogue-script" id="tb-dialogue-script-list">
                        <div style="font-size:12px; color:var(--text-tertiary); margin-bottom:6px;">
                          💡 Нажми на 🔊 у реплики, чтобы слушать с этого места, или кликни по любому слову → в словарь (SRS).
                        </div>
                        ${(lst.turns || [])
                          .map((tr, tIdx) => {
                            const sp = speakerById[tr.speaker] || { name: tr.speaker, role: "" };
                            const isB = tr.speaker === "B";
                            const isActive = listeningActiveTurn === tIdx;
                            return `
                              <div class="tb-turn-row ${isB ? "speaker-b" : "speaker-a"} ${isActive ? "speaking" : ""}" data-turn-row="${tIdx}">
                                <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; margin-bottom:4px;">
                                  <span style="font-size:12px; font-weight:800; color:${isB ? "var(--purple)" : "var(--accent)"};">
                                    ${escapeHtml(sp.name)}${sp.role ? ` · ${escapeHtml(sp.role)}` : ""}
                                  </span>
                                  <button type="button" class="chip-btn" data-lst-from="${tIdx}" style="padding:2px 8px; font-size:11.5px;">🔊 с этой реплики</button>
                                </div>
                                <div class="tb-turn-text">${renderClickableReadingText(tr.text, tIdx)}</div>
                                ${listeningShowRu && tr.ru ? `<div class="tb-turn-ru">${escapeHtml(tr.ru)}</div>` : ""}
                              </div>`;
                          })
                          .join("")}
                      </div>`
                    : ""
                }
              </div>
            </section>

            ${
              lQs.length
                ? `<section class="card tb-section">
                    <div class="section-title" style="margin-bottom:6px;">
                      <span>Вопросы на понимание на слух (Listening Comprehension)</span>
                      <span class="pill ${lAllDone ? (lCorrect === lQs.length ? "green" : "orange") : "blue"}">
                        ${lAnswered} / ${lQs.length}${lAllDone ? ` • Верно: ${lCorrect}/${lQs.length}` : ""}
                      </span>
                    </div>
                    <div style="display:flex; flex-direction:column; gap:14px; margin-top:10px;">
                      ${lQs
                        .map((q, qIdx) => {
                          const chosen = listeningAnswers[qIdx];
                          const isAns = chosen !== undefined;
                          return `
                            <div class="tb-quiz-card">
                              <div class="tb-quiz-q">${qIdx + 1}. ${escapeHtml(q.question)}</div>
                              <div class="tb-quiz-opts">
                                ${q.options
                                  .map((opt, oIdx) => {
                                    let cls = "dq-choice-btn";
                                    if (isAns) {
                                      if (oIdx === q.correct_idx) cls += " correct";
                                      else if (oIdx === chosen) cls += " wrong";
                                    }
                                    return `<button type="button" class="${cls}" data-lq-q="${qIdx}" data-lq-o="${oIdx}" ${isAns ? "disabled" : ""}><span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span><span>${escapeHtml(opt)}</span></button>`;
                                  })
                                  .join("")}
                              </div>
                              ${
                                isAns
                                  ? `<div class="tb-quiz-explain ${chosen === q.correct_idx ? "ok" : "err"}">
                                      <strong>${chosen === q.correct_idx ? "✅ Верно!" : "❌ Не совсем."}</strong> ${escapeHtml(q.explanation_ru || "")}
                                    </div>`
                                  : ""
                              }
                            </div>`;
                        })
                        .join("")}
                    </div>
                  </section>`
                : ""
            }

            <div class="tb-step-footer">
              <button class="btn ghost" id="tb-lst-back">${hasReading ? "← К чтению" : "← К примерам"}</button>
              <button class="btn primary lg" id="tb-lst-next">
                ${hasQuiz ? "Далее: ✅ Проверка →" : "Далее: ⌨️ Практика →"}
              </button>
            </div>
          </div>`;
      } else if (activeStep === "quiz" && hasQuiz) {
        const totalQ = curQuizList.length;
        const answeredCount = Object.keys(quizAnswers).length;
        const correctCount = curQuizList.filter((q, i) => quizAnswers[i] === q.correct_idx).length;
        const allAnswered = answeredCount >= totalQ;

        stepHtml = `
          <div class="tb-article">
            <section class="card tb-section">
              <div class="section-title" style="margin-bottom:6px;">
                <span>Быстрая проверка понимания ${quizVariantNum > 1 ? `· Вариант #${quizVariantNum}` : "(Concept Check)"}</span>
                <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap;">
                  ${quizVariantNum > 1 ? `<span class="pill purple">Новые вопросы</span>` : ""}
                  <span class="pill ${allAnswered ? (correctCount === totalQ ? "green" : "orange") : "blue"}">
                    ${answeredCount} / ${totalQ} отвечено${allAnswered ? ` • Верно: ${correctCount}/${totalQ}` : ""}
                  </span>
                </div>
              </div>
              <p style="margin:0 0 16px; font-size:13.5px; color:var(--text-secondary);">
                Как в учебниках Oxford Practice Grammar — короткий тест на понимание правил перед основной практикой. При повторном запуске подбираются <strong>другие вопросы</strong>.
              </p>

              <div style="display:flex; flex-direction:column; gap:16px;">
                ${curQuizList
                  .map((q, qIdx) => {
                    const chosen = quizAnswers[qIdx];
                    const isAnswered = chosen !== undefined;
                    return `
                      <div class="tb-quiz-card">
                        <div class="tb-quiz-q">${qIdx + 1}. ${escapeHtml(q.question)}</div>
                        <div class="tb-quiz-opts">
                          ${q.options
                            .map((opt, oIdx) => {
                              let cls = "dq-choice-btn";
                              if (isAnswered) {
                                if (oIdx === q.correct_idx) cls += " correct";
                                else if (oIdx === chosen) cls += " wrong";
                              }
                              return `
                                <button type="button" class="${cls}" data-quiz-q="${qIdx}" data-quiz-o="${oIdx}" ${isAnswered ? "disabled" : ""}>
                                  <span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span>
                                  <span>${escapeHtml(opt)}</span>
                                </button>`;
                            })
                            .join("")}
                        </div>
                        ${
                          isAnswered
                            ? `<div class="tb-quiz-explain ${chosen === q.correct_idx ? "ok" : "err"}">
                                <strong>${chosen === q.correct_idx ? "✅ Верно!" : "❌ Не совсем."}</strong> ${escapeHtml(q.explanation)}
                              </div>`
                            : ""
                        }
                      </div>`;
                  })
                  .join("")}
              </div>
            </section>

            <div class="tb-step-footer">
              <button class="btn ghost" id="tb-back-examples">← К примерам</button>
              <div style="display:flex; gap:8px; flex-wrap:wrap;">
                ${allAnswered ? `<button class="btn secondary" id="tb-retry-quiz">🔀 Другие вопросы (новый вариант)</button>` : ""}
                <button class="btn primary lg" id="tb-go-practice">Перейти к упражнениям главы →</button>
              </div>
            </div>
          </div>`;
      } else if (activeStep === "practice") {
        // Step 4: Guided Practice Exercises (Exercise A -> B -> C -> D, each with its own disjoint sentences!)
        const stableExs = [...(topic.exercises || [])].sort((a, b) => String(a.id).localeCompare(String(b.id)));
        const modeMeta = [
          { key: "cloze", code: "A", pill: "indigo", icon: "🧩", title: "Вставка пропусков (Cloze)", desc: "Закрепить ключевую грамматическую форму и предлоги в контексте" },
          { key: "builder", code: "B", pill: "purple", icon: "🧱", title: "Сборка фраз (порядок слов)", desc: "Идеально для отработки порядка слов и сложных конструкций (можно перетаскивать!)" },
          { key: "typing", code: "C", pill: "blue", icon: "⌨️", title: "Полный перевод RU → EN", desc: "Активное воспроизведение с разбором ошибок Smart Diff и Gemini AI" },
          { key: "dictation", code: "D", pill: "orange", icon: "🎧", title: "Диктант на слух", desc: "Закрепить звучание и правописание фраз из этой главы" },
        ];
        const buckets = { cloze: [], builder: [], typing: [], dictation: [] };
        stableExs.forEach((ex, i) => {
          const slotKey = stableExs.length >= 4 ? modeMeta[i % 4].key : "cloze";
          buckets[slotKey].push(ex);
        });
        const exBadgeById = {};
        modeMeta.forEach((m) => {
          buckets[m.key].forEach((ex) => { exBadgeById[ex.id] = m; });
        });

        stepHtml = `
          <div class="tb-article">
            <section class="card tb-section">
              <div class="section-title" style="margin-bottom:6px;">
                <span>Упражнения по главе (от простого к свободному)</span>
                <span class="pill ${doneExCount >= totalExCount && totalExCount > 0 ? "green" : "blue"}">Освоено ${doneExCount} / ${totalExCount}</span>
              </div>
              <p style="margin:0 0 16px; font-size:13.5px; color:var(--text-secondary);">
                В каждом упражнении (A, B, C, D) — <strong>свой уникальный набор предложений без повторов</strong>. Рекомендуемый порядок: <strong>Пропуски → Сборка → Перевод → Диктант</strong>.
              </p>

              <div class="grid-2" style="gap:12px; margin-bottom:14px;">
                ${modeMeta
                  .map((m) => {
                    const list = buckets[m.key];
                    const mDone = list.filter((e) => (e.correct_count || 0) > 0).length;
                    const mTotal = list.length || totalExCount;
                    const isDone = mTotal > 0 && mDone >= mTotal;
                    return `
                    <div class="card interactive tb-ex-launcher" data-launch-mode="${m.key}" data-completed="${isDone ? "1" : "0"}" data-mode-code="${m.code}" data-mode-title="${escapeHtml(m.title)}" data-mode-done="${mDone}" data-mode-total="${mTotal}">
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
                        <span class="pill ${isDone ? "green" : m.pill}">${isDone ? "✓ " : ""}Упражнение ${m.code} • ${mDone}/${mTotal}</span>
                        <span style="font-size:20px;">${m.icon}</span>
                      </div>
                      <strong style="font-size:16px; margin-top:6px;">${m.title}</strong>
                      <span style="font-size:13px; color:var(--text-secondary);">${m.desc}</span>
                    </div>`;
                  })
                  .join("")}
              </div>

              <div class="tb-section-label" style="margin-bottom:8px;">Вывод лексики и конструкций в активную речь</div>
              <div class="grid-2" style="gap:12px; margin-bottom:20px;">
                <div class="card interactive tb-ex-launcher" data-launch-mode="speaking">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
                    <span class="pill green">Упражнение E • Голос</span>
                    <span style="font-size:20px;">🎤</span>
                  </div>
                  <strong style="font-size:16px; margin-top:6px;">Вывод в речь (Голос и Shadowing)</strong>
                  <span style="font-size:13px; color:var(--text-secondary);">Проговорите фразы главы вслух в микрофон и повторите за диктором, чтобы слова перешли в актив</span>
                </div>

                <div class="card interactive tb-ex-launcher" id="tb-launch-chat">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
                    <span class="pill purple">Упражнение F • Диалог</span>
                    <span style="font-size:20px;">💬</span>
                  </div>
                  <strong style="font-size:16px; margin-top:6px;">Живой диалог с AI по лексике главы</strong>
                  <span style="font-size:13px; color:var(--text-secondary);">Используйте ключевые выражения этой главы в свободном разговоре — слова будут отмечаться ✓</span>
                </div>
              </div>

              <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:14px;">
                <div class="tb-section-label" style="margin:0;">Все уникальные фразы в этой главе (${totalExCount})</div>
                <button class="btn secondary sm" id="tb-gen-more-btn">⚡ +10 новых заданий по этой главе ${settings.has_gemini_key ? "(Gemini AI)" : ""}</button>
              </div>
              <div style="display:flex; flex-direction:column; gap:8px; max-height:340px; overflow-y:auto;">
                ${stableExs
                  .map((ex, i) => {
                    const bm = exBadgeById[ex.id];
                    return `
                  <div style="padding:10px 13px; border-radius:12px; background:var(--bg-canvas); border:1px solid var(--border-hairline); display:flex; justify-content:space-between; align-items:center; gap:10px;">
                    <div>
                      <div style="font-size:13.5px; font-weight:600;">${i + 1}. ${escapeHtml(ex.prompt_ru)}</div>
                      <div style="font-size:12px; color:var(--text-secondary); margin-top:2px;">${escapeHtml(ex.hint || ex.error_category)}</div>
                    </div>
                    <div style="display:flex; gap:6px; align-items:center; flex-shrink:0;">
                      ${bm ? `<span class="pill ${bm.pill}" title="${bm.title}">${bm.code}</span>` : ""}
                      ${ex.correct_count > 0 ? `<span class="pill green">✓</span>` : `<span class="pill">Новое</span>`}
                    </div>
                  </div>`;
                  })
                  .join("")}
              </div>
            </section>

            <div class="tb-step-footer">
              ${prevTopic ? `<button class="btn secondary" id="tb-prev-unit">← ${prevTopic.unit_number ? `Unit ${prevTopic.unit_number}` : "Пред. глава"}</button>` : `<button class="btn ghost" id="tb-back-toc">← Оглавление учебника</button>`}
              <button class="btn primary lg" id="tb-go-writing">Далее: ✍️ Письмо главы (${escapeHtml(wt.stage_label.split("·")[1]?.trim() || `Ступень ${wt.tier}`)}) →</button>
            </div>
          </div>`;
      } else if (activeStep === "writing") {
        const wc = countWords(writingDraft);
        const sc = countSentences(writingDraft);
        const pc = countParagraphs(writingDraft);
        const targets = wt.target_phrases || [];
        const usedCount = targets.filter((tp) => isTargetPhraseUsed(writingDraft, tp)).length;
        const inWordRange = wc >= wt.min_words && wc <= Math.round(wt.max_words * 1.25);
        const editorHeight = wt.tier <= 1 ? 115 : wt.tier === 2 ? 150 : wt.tier === 3 ? 200 : 250;
        const bestWritingScore = tProg.writing_best_score || topic.latest_writing?.overall_score || 0;
        const hasGemini = Boolean(settings.has_gemini_key && settings.ai_provider === "gemini");

        stepHtml = `
          <div class="tb-article">
            <!-- Progressive Writing Ladder Strip -->
            <div class="tb-writing-ladder" title="Лестница письменной практики по учебнику">
              ${WRITING_LADDER_TIERS.map((lt) => {
                const cls = lt.tier < wt.tier ? "done" : lt.tier === wt.tier ? "current" : "";
                return `<span class="tb-ladder-step ${cls}">${lt.tier < wt.tier ? "✓ " : ""}${escapeHtml(lt.short)}</span>`;
              }).join("")}
            </div>

            <section class="card tb-section">
              <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; flex-wrap:wrap; margin-bottom:10px;">
                <div>
                  <div style="display:flex; gap:7px; flex-wrap:wrap; align-items:center; margin-bottom:6px;">
                    <span class="pill indigo">✍️ ${escapeHtml(wt.stage_label)}</span>
                    <span class="pill purple">${escapeHtml(wt.level || topic.level)}</span>
                    <span class="pill blue">Цель: ${wt.min_words}–${wt.max_words} слов</span>
                    ${wt.min_paragraphs >= 2 ? `<span class="pill orange">${wt.min_paragraphs}+ абзаца</span>` : `<span class="pill">${wt.min_sentences}+ предл.</span>`}
                    ${bestWritingScore ? `<span class="pill green">✓ Лучший: ${bestWritingScore}/100</span>` : ""}
                  </div>
                  <h2 style="margin:0 0 6px; font-size:20px; letter-spacing:-0.02em;">${escapeHtml(wt.title)}</h2>
                  <p style="margin:0; font-size:14px; color:var(--text-secondary); line-height:1.5;">${escapeHtml(wt.prompt_ru)}</p>
                </div>
                <span class="pill ${hasGemini ? "green" : "blue"}">${hasGemini ? "✦ Gemini AI проверка" : "⚡ Умная проверка"}</span>
              </div>

              ${
                (wt.phrase_warmups || []).length
                  ? `<div class="tb-phrase-warmup-box">
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:8px;">
                        <strong style="font-size:13.5px;">Шаг А · Разминка: начни с коротких словосочетаний</strong>
                        <button type="button" class="chip-btn" id="tb-merge-warmups" style="color:var(--accent); font-weight:700;">↓ Перенести в текст</button>
                      </div>
                      <div class="grid-2" style="gap:9px;">
                        ${wt.phrase_warmups
                          .map(
                            (wu, idx) => `
                          <label class="field" style="margin:0;">
                            <span style="font-size:12px;">${escapeHtml(wu.label)}</span>
                            <input type="text" class="tb-warmup-input" data-warmup-idx="${idx}" value="${escapeHtml(writingWarmups[idx] || "")}" placeholder="${escapeHtml(wu.placeholder)}" />
                          </label>`
                          )
                          .join("")}
                      </div>
                    </div>`
                  : ""
              }

              ${
                targets.length
                  ? `<div style="margin:12px 0;">
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:7px; flex-wrap:wrap;">
                        <span style="font-size:12.5px; font-weight:700; color:var(--text-secondary);">Опорные слова и конструкции главы (нажми, чтобы вставить):</span>
                        <span class="pill ${usedCount >= Math.min(3, targets.length) ? "green" : "blue"}" id="tb-w-targets-pill">Использовано: ${usedCount} / ${targets.length}</span>
                      </div>
                      <div class="tb-target-chips" id="tb-target-chips-wrap">
                        ${targets
                          .map((tp) => {
                            const used = isTargetPhraseUsed(writingDraft, tp);
                            return `<button type="button" class="chip-btn tb-target-chip ${used ? "used" : ""}" data-insert-phrase="${escapeHtml(tp)}">${used ? "✓ " : "+ "}${escapeHtml(tp)}</button>`;
                          })
                          .join("")}
                      </div>
                    </div>`
                  : ""
              }

              <div style="margin-top:10px;">
                ${(wt.phrase_warmups || []).length ? `<div style="font-size:13px; font-weight:700; margin-bottom:6px;">Шаг Б · Собери из этого связный текст:</div>` : ""}
                <textarea class="answer-textarea" id="tb-writing-editor" style="min-height:${editorHeight}px; font-size:15.5px; line-height:1.62;" placeholder="${
                  wt.min_paragraphs >= 2
                    ? "Пишите связный текст здесь... Разделяйте абзацы пустой строкой (Enter × 2)."
                    : wt.tier <= 1
                    ? "Напиши 1–2 законченных предложения на основе словосочетаний выше..."
                    : "Напиши связный текст здесь, используя опорные конструкции главы..."
                }">${escapeHtml(writingDraft)}</textarea>

                ${
                  lang === "de"
                    ? `<div class="umlaut-bar" style="margin-top:8px;">
                        ${["ä", "ö", "ü", "ß", "Ä", "Ö", "Ü"].map((c) => `<button type="button" class="umlaut-key" data-tb-umlaut="${c}">${c}</button>`).join("")}
                      </div>`
                    : ""
                }

                <div class="tb-writing-toolbar">
                  <div class="tb-writing-counters">
                    <span class="pill ${inWordRange ? "green" : "blue"}" id="tb-w-words-pill">Слов: ${wc} / ${wt.min_words}–${wt.max_words}</span>
                    <span class="pill" id="tb-w-sents-pill">Предл.: ${sc}/${wt.min_sentences}</span>
                    ${wt.min_paragraphs >= 2 ? `<span class="pill ${pc >= wt.min_paragraphs ? "green" : ""}" id="tb-w-paras-pill">Абзацев: ${pc}/${wt.min_paragraphs}</span>` : ""}
                  </div>
                  <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
                    ${wt.model_example ? `<button type="button" class="btn ghost sm" id="tb-toggle-model-btn">${writingShowModel ? "Скрыть пример" : "👁 Пример-ориентир"}</button>` : ""}
                    <button type="button" class="btn primary lg" id="tb-submit-writing-btn" ${writingSubmitting ? "disabled" : ""}>
                      ${writingSubmitting ? "⏳ Проверяем текст..." : "✨ Проверить текст"}
                    </button>
                  </div>
                </div>
              </div>

              ${
                (wt.outline_steps || []).length
                  ? `<div class="tb-writing-outline">
                      <strong style="font-size:13px; display:block; margin-bottom:5px;">🧭 Каркас / план для этой ступени:</strong>
                      <div style="display:flex; flex-direction:column; gap:4px; font-size:13px; color:var(--text-secondary);">
                        ${wt.outline_steps.map((s) => `<div>${escapeHtml(s)}</div>`).join("")}
                      </div>
                    </div>`
                  : ""
              }

              ${
                writingShowModel && wt.model_example
                  ? `<div style="margin-top:12px; padding:13px 15px; border-radius:14px; background:var(--indigo-soft); border:1px solid var(--border-strong);">
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:6px; flex-wrap:wrap;">
                        <strong style="font-size:13px; color:var(--indigo);">📖 Пример-ориентир (не списывай — напиши про себя!)</strong>
                        <button type="button" class="chip-btn" id="tb-say-model">🔊 Слушать</button>
                      </div>
                      <div style="font-size:14px; line-height:1.55; white-space:pre-line;">${escapeHtml(wt.model_example)}</div>
                    </div>`
                  : ""
              }
            </section>

            ${renderTbWritingEval(writingEval, wt)}

            <div class="tb-step-footer">
              <button class="btn ghost" id="tb-back-practice">← К практике главы</button>
              ${
                nextTopic
                  ? `<button class="btn primary lg" id="tb-next-unit">Следующая глава: ${nextTopic.unit_number ? `Unit ${nextTopic.unit_number} · ` : ""}${escapeHtml(nextTopic.title.slice(0, 32))}${nextTopic.title.length > 32 ? "…" : ""} →</button>`
                  : `<button class="btn primary lg" id="tb-back-toc-end">🏆 К оглавлению учебника</button>`
              }
            </div>
          </div>`;
      }

      root.innerHTML = `
        <div class="page-header" style="margin-bottom:14px;">
          <div>
            <button class="btn ghost sm" id="back-to-courses" style="margin-bottom:6px; padding-left:0;">← Оглавление учебника</button>
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:6px;">
              ${ch.unit_number ? `<span class="pill purple">Unit ${ch.unit_number}</span>` : ""}
              <span class="pill indigo">${escapeHtml(topic.level)}</span>
              <span class="pill blue">${escapeHtml(topic.category)}</span>
              ${topic.is_custom ? `<span class="pill purple">Мой PDF / конспект</span>` : ""}
            </div>
            <h1 class="page-title">${escapeHtml(topic.title)}</h1>
            <p class="page-subtitle">${escapeHtml(topic.subtitle)}</p>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            ${topic.is_custom ? `<button class="btn danger sm" id="delete-topic-btn">${ICONS.trash} Удалить</button>` : ""}
            <button class="btn primary" id="quick-practice-btn">⚡ Сразу к практике (${totalExCount})</button>
          </div>
        </div>

        <!-- 4-Step Textbook Lesson Stepper -->
        <div class="tb-stepper">
          ${steps
            .map(
              (st) => `
            <button type="button" class="tb-step-tab ${activeStep === st.id ? "active" : ""} ${st.done ? "done" : ""}" data-tb-step="${st.id}">
              <span class="tb-step-badge">${st.done ? "✓" : st.num}</span>
              <span>${st.icon} ${st.label}</span>
            </button>`
            )
            .join("")}
        </div>

        ${stepHtml}
      `;

      // Bindings for Chapter View
      const backToToc = async () => {
        stopSpeaking();
        if (selectedTopicId) {
          saveTextbookBookmark(lang, settings, { topicId: selectedTopicId, step: activeStep, active: false });
        }
        selectedTopicId = null;
        loadedTopic = null;
        await draw();
        scrollTopNow();
      };
      root.querySelector("#back-to-courses")?.addEventListener("click", backToToc);
      root.querySelector("#tb-back-toc")?.addEventListener("click", backToToc);
      root.querySelector("#tb-back-toc-end")?.addEventListener("click", backToToc);
      root.querySelector("#quick-practice-btn")?.addEventListener("click", () => {
        navigate("practice", { mode: "topic", topicId: topic.id, practiceMode: "cloze" });
      });
      root.querySelector("#delete-topic-btn")?.addEventListener("click", async () => {
        await api.deleteTopic(topic.id);
        toast("Пользовательская тема удалена");
        saveTextbookBookmark(lang, settings, null);
        selectedTopicId = null;
        loadedTopic = null;
        await navigate("courses", { showToc: true });
      });

      root.querySelectorAll("[data-tb-step]").forEach((btn) => {
        btn.addEventListener("click", () => goStep(btn.getAttribute("data-tb-step")));
      });

      // Theory -> Vocab (or Examples)
      root.querySelector("#tb-go-examples")?.addEventListener("click", async () => {
        const wasRead = Boolean(tProg.theory_read);
        await saveTopicStepProgress(settings, topic.id, { theory_read: true });
        if (!wasRead) {
          await api.logActivity({ language_code: lang, xp: 12, drills: 2, minutes: ch.reading_minutes || 3 }).catch(() => {});
          refresh({ silent: true }).catch(() => {});
          syncWidgetToGist(lang).catch(() => {});
          toast("✓ Теория пройдена (+2 задания в зачёт дня!)");
        }
        await goStep(hasVocab ? "vocab" : "examples");
      });
      root.querySelector("#tb-back-theory")?.addEventListener("click", () => goStep(hasVocab ? "vocab" : "theory"));

      // Step 2: Unit Quizlet Vocabulary Studio bindings
      root.querySelector("#tb-vocab-back-theory")?.addEventListener("click", () => goStep("theory"));
      root.querySelector("#tb-vocab-go-examples")?.addEventListener("click", () => goStep("examples"));
      root.querySelectorAll("[data-say-uv]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const vw = unitVocab[Number(btn.getAttribute("data-say-uv"))];
          if (vw) say(vw.term, ttsRate);
        });
      });
      const launchQuizlet = (modeKey) => {
        quizletActiveMode = modeKey || "mix";
        draw();
        scrollTopNow();
      };
      root.querySelector("#tb-start-qz-learn")?.addEventListener("click", () => launchQuizlet("learn"));
      root.querySelector("#tb-start-qz-mix")?.addEventListener("click", () => launchQuizlet("mix"));
      root.querySelectorAll("[data-start-qz]").forEach((btn) => {
        btn.addEventListener("click", () => launchQuizlet(btn.getAttribute("data-start-qz")));
      });
      if (activeStep === "vocab" && quizletActiveMode) {
        const stageEl = root.querySelector("#tb-quizlet-stage");
        if (stageEl) {
          if (quizletCleanup) quizletCleanup();
          quizletCleanup = mountUnitQuizlet(stageEl, {
            words: unitVocab,
            lang,
            settings,
            initialMode: quizletActiveMode,
            onWordUpdated: (updatedCard) => {
              const targetCard = unitVocab.find((x) => x.id === updatedCard.id);
              if (targetCard) Object.assign(targetCard, updatedCard);
            },
            onStatsChanged: () => {
              refresh({ silent: true }).catch(() => {});
            },
            onExit: () => {
              quizletActiveMode = null;
              quizletCleanup = null;
              draw();
              scrollTopNow();
            },
            toast,
          });
        }
      }

      // Examples audio & SRS
      root.querySelectorAll("[data-say-ex]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const ex = (ch.examples || [])[Number(btn.getAttribute("data-say-ex"))];
          if (ex) say(ex.en, ttsRate);
        });
      });
      root.querySelectorAll("[data-say-slow]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const ex = (ch.examples || [])[Number(btn.getAttribute("data-say-slow"))];
          if (ex) say(ex.en, 0.75);
        });
      });
      root.querySelectorAll("[data-save-ex]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const ex = (ch.examples || [])[Number(btn.getAttribute("data-save-ex"))];
          if (!ex) return;
          try {
            await api.addVocab({
              language_code: lang,
              term: ex.en,
              translation_ru: ex.ru,
              topic_tag: topic.category || topic.title,
              example_target: ex.en,
              example_ru: ex.ru,
            });
            btn.textContent = "✓ В словаре";
            btn.disabled = true;
            toast("Фраза с переводом добавлена в словарь (SRS)!");
          } catch (err) {
            toast(`Ошибка: ${err.message}`);
          }
        });
      });
      root.querySelectorAll("[data-save-pattern]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const pat = btn.getAttribute("data-save-pattern") || "";
          const lowPat = pat.toLowerCase().replace(/\.\.\./g, "").trim();
          const matchedEx =
            (ch.examples || []).find((ex) => ex.en.toLowerCase().includes(lowPat.slice(0, 12))) ||
            (topic.exercises || []).find((ex) => (ex.target_text || "").toLowerCase().includes(lowPat.slice(0, 12)));
          openWordModal({
            term: pat,
            translation_ru: matchedEx?.ru || matchedEx?.prompt_ru || "",
            topic_tag: topic.category || "Конструкции",
            example_target: matchedEx?.en || matchedEx?.target_text || "",
          });
        });
      });

      // Prep vocabulary cards audio & SRS
      const prepList = [];
      const prepSeen = new Set();
      for (const ex of topic.exercises || []) {
        const ans = (ex.cloze_answer || "").trim();
        if (!ans || prepSeen.has(ans.toLowerCase())) continue;
        prepSeen.add(ans.toLowerCase());
        prepList.push(ex);
      }
      root.querySelectorAll("[data-say-prep]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const ex = prepList[Number(btn.getAttribute("data-say-prep"))];
          if (ex) say(ex.target_text, ttsRate);
        });
      });
      root.querySelectorAll("[data-save-prep]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const ex = prepList[Number(btn.getAttribute("data-save-prep"))];
          if (!ex) return;
          openWordModal({
            term: ex.cloze_answer || ex.target_text,
            translation_ru: ex.prompt_ru || "",
            topic_tag: topic.category || topic.title,
            example_target: ex.target_text || "",
          });
        });
      });

      root.querySelector("#tb-go-quiz-or-practice")?.addEventListener("click", async () => {
        const wasSeen = Boolean(tProg.examples_seen);
        await saveTopicStepProgress(settings, topic.id, { theory_read: true, examples_seen: true });
        if (!wasSeen) {
          await api.logActivity({ language_code: lang, xp: 10, drills: 2, minutes: 2 }).catch(() => {});
          refresh({ silent: true }).catch(() => {});
          syncWidgetToGist(lang).catch(() => {});
          toast("✓ Примеры изучены (+2 задания в зачёт дня!)");
        }
        await goStep(hasReading ? "reading" : hasListening ? "listening" : hasQuiz ? "quiz" : "practice");
      });

      // Reading Lab bindings
      if (activeStep === "reading" && hasReading) {
        const rd = ch.reading;
        root.querySelector("#tb-read-all-audio")?.addEventListener("click", () => {
          const fullText = (rd.paragraphs || []).map((p) => p.en).join(" ");
          say(fullText, ttsRate);
        });
        root.querySelector("#tb-toggle-reading-ru")?.addEventListener("click", () => {
          readingShowRu = !readingShowRu;
          draw();
        });
        root.querySelectorAll("[data-say-rpara]").forEach((btn) => {
          btn.addEventListener("click", () => {
            const p = (rd.paragraphs || [])[Number(btn.getAttribute("data-say-rpara"))];
            if (p) say(p.en, ttsRate);
          });
        });
        root.querySelectorAll("[data-save-rkw]").forEach((btn) => {
          btn.addEventListener("click", async () => {
            const kw = (rd.key_words || [])[Number(btn.getAttribute("data-save-rkw"))];
            if (!kw) return;
            try {
              const ctxPara = (rd.paragraphs || []).find((p) => p.en.toLowerCase().includes(kw.term.toLowerCase())) || rd.paragraphs?.[0];
              await api.addVocab({
                language_code: lang,
                term: kw.term,
                translation_ru: kw.ru,
                topic_tag: topic.category || topic.title,
                example_target: ctxPara?.en || "",
                example_ru: ctxPara?.ru || "",
                level: rd.cefr || topic.level,
              });
              btn.innerHTML = `✓ ${escapeHtml(kw.term)}`;
              btn.disabled = true;
              toast(`«${kw.term}» добавлено в словарь (SRS)!`);
            } catch (err) {
              toast(`Ошибка: ${err.message}`);
            }
          });
        });
        root.querySelectorAll(".tb-reading-en .tb-click-word").forEach((sp) => {
          sp.addEventListener("click", () => {
            const word = sp.getAttribute("data-cw") || "";
            const pIdx = Number(sp.getAttribute("data-cw-ctx") || 0);
            const para = (rd.paragraphs || [])[pIdx];
            say(word, ttsRate);
            openWordModal({
              term: word,
              translation_ru: "",
              topic_tag: topic.category || topic.title,
              example_target: para?.en || "",
            });
          });
        });
        root.querySelectorAll("[data-rq-q]").forEach((btn) => {
          btn.addEventListener("click", async () => {
            const qIdx = Number(btn.getAttribute("data-rq-q"));
            const oIdx = Number(btn.getAttribute("data-rq-o"));
            if (readingAnswers[qIdx] !== undefined) return;
            readingAnswers[qIdx] = oIdx;
            const rQs = rd.questions || [];
            const isOk = oIdx === rQs[qIdx]?.correct_idx;
            api.logActivity({ language_code: lang, xp: isOk ? 6 : 2, drills: 1, minutes: 0.6 })
              .then(() => { refresh({ silent: true }).catch(() => {}); syncWidgetToGist(lang).catch(() => {}); })
              .catch(() => {});
            if (Object.keys(readingAnswers).length >= rQs.length) {
              await saveTopicStepProgress(settings, topic.id, { reading_done: true });
              toast("✓ Чтение главы завершено!");
            }
            draw();
          });
        });
        root.querySelector("#tb-reading-back")?.addEventListener("click", () => goStep("examples"));
        root.querySelector("#tb-reading-next")?.addEventListener("click", async () => {
          await saveTopicStepProgress(settings, topic.id, { reading_done: true });
          await goStep(hasListening ? "listening" : hasQuiz ? "quiz" : "practice");
        });
      }

      // Multi-Voice Listening Lab bindings
      if (activeStep === "listening" && hasListening) {
        const lst = ch.listening;
        const speakerById = Object.fromEntries((lst.speakers || []).map((s) => [s.id, s]));
        const updateLiveListeningUI = (turnIdx, isDone = false) => {
          const statusEl = root.querySelector("#tb-lst-live-status");
          const playBtn = root.querySelector("#tb-lst-play-btn");
          if (isDone) {
            if (statusEl) statusEl.textContent = `✓ Диалог прослушан (${(lst.turns || []).length} реплик)`;
            if (playBtn) {
              playBtn.textContent = "▶ Слушать диалог (2 голоса)";
              playBtn.classList.remove("danger");
              playBtn.classList.add("primary");
            }
            root.querySelectorAll("[data-turn-row]").forEach((r) => r.classList.remove("speaking"));
            return;
          }
          const tr = (lst.turns || [])[turnIdx];
          const sp = tr ? speakerById[tr.speaker] : null;
          if (statusEl && sp) {
            statusEl.textContent = `🎙 Говорит ${sp.name} · реплика ${turnIdx + 1} / ${(lst.turns || []).length}`;
          }
          root.querySelectorAll("[data-turn-row]").forEach((r) => {
            const match = Number(r.getAttribute("data-turn-row")) === turnIdx;
            r.classList.toggle("speaking", match);
          });
        };

        const startDialogueFrom = (startIndex = 0) => {
          stopListeningAudio();
          listeningPlaying = true;
          listeningActiveTurn = startIndex;
          const playBtn = root.querySelector("#tb-lst-play-btn");
          if (playBtn) {
            playBtn.textContent = "⏹ Остановить диалог";
            playBtn.classList.remove("primary");
            playBtn.classList.add("danger");
          }
          listeningDialogueCtrl = playDialogueSequence(lst.turns || [], lst.speakers || [], {
            lang,
            rate: listeningRate,
            startIndex,
            onTurnStart: (tIdx) => {
              listeningActiveTurn = tIdx;
              updateLiveListeningUI(tIdx, false);
            },
            onComplete: () => {
              listeningPlaying = false;
              listeningActiveTurn = -1;
              listeningDialogueCtrl = null;
              updateLiveListeningUI(-1, true);
            },
          });
        };

        root.querySelector("#tb-lst-play-btn")?.addEventListener("click", () => {
          if (listeningPlaying) {
            stopListeningAudio();
            updateLiveListeningUI(-1, true);
          } else {
            startDialogueFrom(0);
          }
        });
        root.querySelectorAll("[data-lst-rate]").forEach((btn) => {
          btn.addEventListener("click", () => {
            listeningRate = Number(btn.getAttribute("data-lst-rate") || 1.0);
            if (listeningPlaying) startDialogueFrom(Math.max(0, listeningActiveTurn));
            else draw();
          });
        });
        root.querySelector("#tb-lst-toggle-script")?.addEventListener("click", () => {
          listeningShowScript = !listeningShowScript;
          draw();
        });
        root.querySelector("#tb-lst-toggle-ru")?.addEventListener("click", () => {
          listeningShowRu = !listeningShowRu;
          draw();
        });
        root.querySelectorAll("[data-lst-from]").forEach((btn) => {
          btn.addEventListener("click", () => startDialogueFrom(Number(btn.getAttribute("data-lst-from") || 0)));
        });
        root.querySelectorAll(".tb-turn-text .tb-click-word").forEach((sp) => {
          sp.addEventListener("click", () => {
            const word = sp.getAttribute("data-cw") || "";
            const tIdx = Number(sp.getAttribute("data-cw-ctx") || 0);
            const tr = (lst.turns || [])[tIdx];
            say(word, ttsRate);
            openWordModal({
              term: word,
              translation_ru: "",
              topic_tag: topic.category || topic.title,
              example_target: tr?.text || "",
            });
          });
        });
        root.querySelectorAll("[data-lq-q]").forEach((btn) => {
          btn.addEventListener("click", async () => {
            const qIdx = Number(btn.getAttribute("data-lq-q"));
            const oIdx = Number(btn.getAttribute("data-lq-o"));
            if (listeningAnswers[qIdx] !== undefined) return;
            listeningAnswers[qIdx] = oIdx;
            const lQs = lst.questions || [];
            const isOk = oIdx === lQs[qIdx]?.correct_idx;
            api.logActivity({ language_code: lang, xp: isOk ? 6 : 2, drills: 1, minutes: 0.6 })
              .then(() => { refresh({ silent: true }).catch(() => {}); syncWidgetToGist(lang).catch(() => {}); })
              .catch(() => {});
            if (Object.keys(listeningAnswers).length >= lQs.length) {
              await saveTopicStepProgress(settings, topic.id, { listening_done: true });
              toast("✓ Аудирование главы пройдено!");
            }
            draw();
          });
        });
        root.querySelector("#tb-lst-back")?.addEventListener("click", () => goStep(hasReading ? "reading" : "examples"));
        root.querySelector("#tb-lst-next")?.addEventListener("click", async () => {
          await saveTopicStepProgress(settings, topic.id, { listening_done: true });
          await goStep(hasQuiz ? "quiz" : "practice");
        });
      }

      // Concept Check Quiz
      root.querySelectorAll("[data-quiz-q]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const qIdx = Number(btn.getAttribute("data-quiz-q"));
          const oIdx = Number(btn.getAttribute("data-quiz-o"));
          if (quizAnswers[qIdx] !== undefined) return;
          quizAnswers[qIdx] = oIdx;
          const isQCorrect = oIdx === curQuizList[qIdx]?.correct_idx;
          api.logActivity({ language_code: lang, xp: isQCorrect ? 6 : 2, drills: 1, minutes: 0.4 })
            .then(() => {
              refresh({ silent: true }).catch(() => {});
              syncWidgetToGist(lang).catch(() => {});
            })
            .catch(() => {});
          if (Object.keys(quizAnswers).length >= curQuizList.length) {
            const corr = curQuizList.filter((q, i) => quizAnswers[i] === q.correct_idx).length;
            await saveTopicStepProgress(settings, topic.id, {
              theory_read: true,
              examples_seen: true,
              quiz_passed: corr >= Math.ceil(curQuizList.length * 0.6),
              quiz_score: corr,
            });
            syncWidgetToGist(lang, { force: true }).catch(() => {});
            if (corr === curQuizList.length) {
              toast(`🎉 Отлично! ${corr}/${curQuizList.length} в проверке понимания!`);
            }
          }
          draw();
        });
      });
      root.querySelector("#tb-back-examples")?.addEventListener("click", () => goStep("examples"));
      root.querySelector("#tb-retry-quiz")?.addEventListener("click", async () => {
        let fresh = buildFreshQuizVariant(topic, ch, usedQuizKeys, 3);
        if (!fresh.length) {
          usedQuizKeys = new Set();
          fresh = buildFreshQuizVariant(topic, ch, usedQuizKeys, 3);
        }
        if (fresh.length) {
          activeQuizQuestions = fresh;
          quizVariantNum += 1;
          toast(`🔀 Подобрано ${fresh.length} новых вопроса по теме!`);
        }
        quizAnswers = {};
        await draw();
        scrollTopNow();
      });
      root.querySelector("#tb-go-practice")?.addEventListener("click", () => goStep("practice"));

      // Practice launchers (ask before re-running a completed exercise, or suggest the next unfinished one!)
      const launchModeNow = (pMode) => {
        navigate("practice", { mode: "topic", topicId: topic.id, practiceMode: pMode, limit: Math.max(15, totalExCount) });
      };

      const openRedoExerciseModal = (card) => {
        const pMode = card.getAttribute("data-launch-mode");
        const code = card.getAttribute("data-mode-code") || "";
        const mTitle = card.getAttribute("data-mode-title") || "";
        const mTotal = card.getAttribute("data-mode-total") || "";

        // Find another unfinished exercise card (A-D) to suggest
        const allCards = Array.from(root.querySelectorAll("[data-launch-mode][data-mode-code]"));
        const nextUnfinished = allCards.find((c) => c.getAttribute("data-completed") !== "1");

        document.getElementById("tb-redo-backdrop")?.remove();
        const backdrop = document.createElement("div");
        backdrop.id = "tb-redo-backdrop";
        backdrop.className = "modal-backdrop";

        let altActionHtml = "";
        let altActionType = "";
        let altModeKey = "";
        if (nextUnfinished) {
          altActionType = "mode";
          altModeKey = nextUnfinished.getAttribute("data-launch-mode") || "";
          const nCode = nextUnfinished.getAttribute("data-mode-code") || "";
          const nTitle = nextUnfinished.getAttribute("data-mode-title") || "";
          const nDone = nextUnfinished.getAttribute("data-mode-done") || "0";
          const nTotal = nextUnfinished.getAttribute("data-mode-total") || "";
          altActionHtml = `<button type="button" class="btn primary" id="tb-redo-next-btn" style="width:100%; justify-content:center;">→ Перейти к: Упражнение ${escapeHtml(nCode)} (${escapeHtml(nTitle)} · ${nDone}/${nTotal})</button>`;
        } else if (!tProg.writing_done && !topic.latest_writing) {
          altActionType = "writing";
          altActionHtml = `<button type="button" class="btn primary" id="tb-redo-next-btn" style="width:100%; justify-content:center;">✍️ Перейти к письму главы</button>`;
        } else if (nextTopic) {
          altActionType = "next_unit";
          altActionHtml = `<button type="button" class="btn primary" id="tb-redo-next-btn" style="width:100%; justify-content:center;">📖 Следующая глава: Unit ${nextTopic.unit_number || ""}</button>`;
        }

        backdrop.innerHTML = `
          <div class="modal-sheet" style="max-width:440px;">
            <div style="display:flex; align-items:center; gap:8px; margin-bottom:8px;">
              <span class="pill green">✓ Пройдено (${escapeHtml(mTotal)}/${escapeHtml(mTotal)})</span>
              <span class="pill">Упражнение ${escapeHtml(code)}</span>
            </div>
            <h3 style="margin:0 0 6px; font-size:19px; letter-spacing:-0.02em;">Вы хотите пройти эти вопросы заново?</h3>
            <p style="margin:0 0 16px; font-size:13.5px; color:var(--text-secondary); line-height:1.5;">
              Раздел «<strong>${escapeHtml(mTitle)}</strong>» уже полностью выполнен. Можно закрепить его ещё раз или перейти к следующему заданию.
            </p>
            <div style="display:flex; flex-direction:column; gap:9px;">
              ${altActionHtml}
              <button type="button" class="btn ${altActionHtml ? "secondary" : "primary"}" id="tb-redo-confirm-btn" style="width:100%; justify-content:center;">🔁 Пройти заново (${escapeHtml(mTotal)} вопросов)</button>
              <button type="button" class="btn ghost" id="tb-redo-stay-btn" style="width:100%; justify-content:center;">Остаться здесь</button>
            </div>
          </div>`;

        document.body.appendChild(backdrop);
        const closeModal = () => backdrop.remove();
        backdrop.addEventListener("click", (ev) => { if (ev.target === backdrop) closeModal(); });
        backdrop.querySelector("#tb-redo-stay-btn")?.addEventListener("click", closeModal);
        backdrop.querySelector("#tb-redo-confirm-btn")?.addEventListener("click", () => {
          closeModal();
          launchModeNow(pMode);
        });
        backdrop.querySelector("#tb-redo-next-btn")?.addEventListener("click", () => {
          closeModal();
          if (altActionType === "mode" && altModeKey) launchModeNow(altModeKey);
          else if (altActionType === "writing") goStep("writing");
          else if (altActionType === "next_unit" && nextTopic) openChapter(nextTopic.id, "theory");
        });
      };

      root.querySelectorAll("[data-launch-mode]").forEach((card) => {
        card.addEventListener("click", () => {
          const pMode = card.getAttribute("data-launch-mode");
          if (card.getAttribute("data-completed") === "1") {
            openRedoExerciseModal(card);
            return;
          }
          launchModeNow(pMode);
        });
      });
      root.querySelector("#tb-launch-chat")?.addEventListener("click", () => {
        const phraseTargets = (topic.key_patterns || []).filter((p) => !isAbstractFormula(p));
        const fallbackTargets = (ch.examples || []).map((e) => e.highlight).filter(Boolean);
        const targetVocab = [...new Set([...phraseTargets, ...fallbackTargets])].slice(0, 8);
        const scenarioId =
          topic.id === "en_lex_career_it"
            ? "en_tech_interview"
            : topic.track === "jku_ai" || topic.id === "en_lex_study_life" || topic.id === "en_lex_debate_c1"
            ? "en_jku_office_hours"
            : "";
        navigate("chat", {
          topicTitle: topic.title,
          targetVocab,
          scenarioId,
          level: topic.level || "B2",
        });
      });
      root.querySelector("#tb-gen-more-btn")?.addEventListener("click", async (e) => {
        const btn = e.currentTarget;
        btn.disabled = true;
        btn.textContent = "⏳ Генерируем +10 новых заданий...";
        try {
          const res = await api.generateMoreExercises({
            language_code: lang,
            topic_id: topic.id,
            topic_title: topic.title,
            level: topic.level,
            count: 10,
            exclude_ids: (topic.exercises || []).map((x) => x.id),
          });
          if (res.items?.length) {
            toast(`✦ Добавлено ${res.items.length} новых заданий в главу!`);
            loadedTopic = null;
            await refresh({ silent: true });
            await draw();
          } else {
            toast("Не удалось добавить новые задания — проверьте ключ Gemini в Настройках.");
            btn.disabled = false;
            btn.textContent = "⚡ +10 новых заданий по этой главе";
          }
        } catch (err) {
          toast(`Ошибка: ${err.message}`);
          btn.disabled = false;
          btn.textContent = "⚡ +10 новых заданий по этой главе";
        }
      });
      root.querySelector("#tb-prev-unit")?.addEventListener("click", () => prevTopic && openChapter(prevTopic.id, "theory"));
      root.querySelector("#tb-next-unit")?.addEventListener("click", () => nextTopic && openChapter(nextTopic.id, "theory"));
      root.querySelector("#tb-go-writing")?.addEventListener("click", () => goStep("writing"));
      root.querySelector("#tb-back-practice")?.addEventListener("click", () => goStep("practice"));

      // Step 5: Progressive Writing Lab bindings
      const wEditor = root.querySelector("#tb-writing-editor");
      let lastFocusedInput = wEditor;
      const updateWritingLiveCounters = () => {
        const val = wEditor?.value || "";
        writingDraft = val;
        const wc = countWords(val);
        const sc = countSentences(val);
        const pc = countParagraphs(val);
        const inRange = wc >= wt.min_words && wc <= Math.round(wt.max_words * 1.25);
        const wPill = root.querySelector("#tb-w-words-pill");
        if (wPill) {
          wPill.textContent = `Слов: ${wc} / ${wt.min_words}–${wt.max_words}`;
          wPill.className = `pill ${inRange ? "green" : "blue"}`;
        }
        const sPill = root.querySelector("#tb-w-sents-pill");
        if (sPill) sPill.textContent = `Предл.: ${sc}/${wt.min_sentences}`;
        const pPill = root.querySelector("#tb-w-paras-pill");
        if (pPill) {
          pPill.textContent = `Абзацев: ${pc}/${wt.min_paragraphs}`;
          pPill.className = `pill ${pc >= wt.min_paragraphs ? "green" : ""}`;
        }
        const targets = wt.target_phrases || [];
        let usedCnt = 0;
        root.querySelectorAll("[data-insert-phrase]").forEach((chip) => {
          const phrase = chip.getAttribute("data-insert-phrase") || "";
          const used = isTargetPhraseUsed(val, phrase);
          if (used) usedCnt += 1;
          chip.classList.toggle("used", used);
          chip.textContent = `${used ? "✓ " : "+ "}${phrase}`;
        });
        const tPill = root.querySelector("#tb-w-targets-pill");
        if (tPill) {
          tPill.textContent = `Использовано: ${usedCnt} / ${targets.length}`;
          tPill.className = `pill ${usedCnt >= Math.min(3, targets.length) ? "green" : "blue"}`;
        }
      };

      wEditor?.addEventListener("focus", () => { lastFocusedInput = wEditor; });
      wEditor?.addEventListener("input", updateWritingLiveCounters);
      root.querySelectorAll(".tb-warmup-input").forEach((inp) => {
        inp.addEventListener("focus", () => { lastFocusedInput = inp; });
        inp.addEventListener("input", () => {
          writingWarmups[inp.getAttribute("data-warmup-idx")] = inp.value;
        });
      });

      root.querySelector("#tb-merge-warmups")?.addEventListener("click", () => {
        const pieces = Object.keys(writingWarmups)
          .sort((a, b) => Number(a) - Number(b))
          .map((k) => (writingWarmups[k] || "").trim())
          .filter(Boolean);
        if (!pieces.length) {
          toast("Сначала впиши 1–2 коротких словосочетания в поля разминки выше");
          return;
        }
        const merged = pieces.join(". ") + (/[.!?]$/.test(pieces[pieces.length - 1]) ? "" : ".");
        if (wEditor) {
          wEditor.value = wEditor.value.trim() ? `${wEditor.value.trim()} ${merged}` : merged;
          wEditor.focus();
          updateWritingLiveCounters();
          toast("Словосочетания перенесены — теперь преврати их в законченные предложения!");
        }
      });

      root.querySelectorAll("[data-insert-phrase]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const phrase = btn.getAttribute("data-insert-phrase") || "";
          const targetEl = lastFocusedInput || wEditor;
          if (!targetEl) return;
          const start = targetEl.selectionStart ?? targetEl.value.length;
          const end = targetEl.selectionEnd ?? targetEl.value.length;
          const before = targetEl.value.slice(0, start);
          const after = targetEl.value.slice(end);
          const pad = before && !/\s$/.test(before) ? " " : "";
          targetEl.value = `${before}${pad}${phrase}${after ? (after.startsWith(" ") ? "" : " ") : " "}${after}`.replace(/\s{2,}$/, " ");
          const newPos = before.length + pad.length + phrase.length + 1;
          targetEl.focus();
          if (typeof targetEl.setSelectionRange === "function") targetEl.setSelectionRange(newPos, newPos);
          if (targetEl === wEditor) updateWritingLiveCounters();
          else writingWarmups[targetEl.getAttribute("data-warmup-idx")] = targetEl.value;
        });
      });

      root.querySelectorAll("[data-tb-umlaut]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const chU = btn.getAttribute("data-tb-umlaut") || "";
          const targetEl = lastFocusedInput || wEditor;
          if (!targetEl) return;
          const s = targetEl.selectionStart ?? targetEl.value.length;
          const e = targetEl.selectionEnd ?? targetEl.value.length;
          targetEl.value = targetEl.value.slice(0, s) + chU + targetEl.value.slice(e);
          targetEl.focus();
          if (typeof targetEl.setSelectionRange === "function") targetEl.setSelectionRange(s + 1, s + 1);
          if (targetEl === wEditor) updateWritingLiveCounters();
        });
      });

      root.querySelector("#tb-toggle-model-btn")?.addEventListener("click", () => {
        writingShowModel = !writingShowModel;
        draw();
      });
      root.querySelector("#tb-say-model")?.addEventListener("click", () => {
        if (wt.model_example) say(wt.model_example, ttsRate);
      });
      root.querySelector("#tb-say-upgraded")?.addEventListener("click", () => {
        if (writingEval?.upgraded_excerpt) say(writingEval.upgraded_excerpt, ttsRate);
      });

      root.querySelector("#tb-submit-writing-btn")?.addEventListener("click", async () => {
        const textToCheck = (wEditor?.value || writingDraft || "").trim();
        if (countWords(textToCheck) < 4) {
          toast("Напиши хотя бы 4–5 слов перед проверкой!");
          wEditor?.focus();
          return;
        }
        writingDraft = textToCheck;
        writingSubmitting = true;
        draw();
        try {
          const res = await api.evaluateWriting({
            language_code: lang,
            task_id: `tb_write_${topic.id}`,
            custom_topic: `Unit ${ch.unit_number || ""}: ${wt.title}`,
            text: textToCheck,
            tier: wt.tier,
            min_words: wt.min_words,
            max_words: wt.max_words,
            min_sentences: wt.min_sentences,
            min_paragraphs: wt.min_paragraphs,
            target_phrases: wt.target_phrases || [],
            register: wt.register || "neutral",
            level: wt.level || topic.level,
            title: wt.title,
          });
          writingEval = res.evaluation;
          loadedTopic.latest_writing = {
            text_content: textToCheck,
            overall_score: res.evaluation?.overall_score || 0,
            feedback: res.evaluation,
          };
          const prevBest = Number(tProg.writing_best_score || 0);
          const newScore = Number(res.evaluation?.overall_score || 0);
          await saveTopicStepProgress(settings, topic.id, {
            writing_done: true,
            writing_best_score: Math.max(prevBest, newScore),
          });
          refresh({ silent: true }).catch(() => {});
          syncWidgetToGist(lang, { force: true }).catch(() => {});
          toast(`✅ Текст проверен (${newScore}/100) · +3 задания в зачёт дня!`);
        } catch (err) {
          toast(`Ошибка проверки: ${err.message}`);
        } finally {
          writingSubmitting = false;
          await draw();
          root.querySelector("#tb-writing-eval-box")?.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
      return;
    }

    // =========================================================================
    // VIEW A: TEXTBOOK TABLE OF CONTENTS (SEQUENTIAL UNIT 1 -> UNIT 13 ROADMAP)
    // =========================================================================
    const topics = orderedTopics;
    const isIdiomUnit = (t) => /идиом/i.test(`${t.category || ""} ${t.title || ""}`);
    const filtered =
      activeTrack === "all"
        ? topics
        : activeTrack === "idioms"
        ? topics.filter(isIdiomUnit)
        : activeTrack === "cefr"
        ? topics.filter((t) => (t.unit_number ? t.unit_number <= 9 : t.track === "cefr"))
        : activeTrack === "grammar"
        ? topics.filter((t) => (t.unit_number ? t.unit_number >= 10 && t.unit_number <= 19 : t.track === "grammar"))
        : topics.filter((t) => t.track === activeTrack);

    const examResults = loadLevelExamResults(settings);
    const availableExams = lang === "en" ? LEVEL_EXAMS_CONFIG.filter((ex) => topics.some((t) => ex.levelsMatch.includes(t.level))) : [];
    const passedExamsCount = availableExams.filter((ex) => examResults[ex.id]?.passed).length;

    // Compute overall chapter completion (theory + reading + listening + quiz + exercises)
    const calcChapterPct = (t) => {
      const tp = tbProg[t.id] || {};
      const theoryPt = tp.theory_read ? 15 : 0;
      const readPt = tp.reading_done ? 10 : 0;
      const listPt = tp.listening_done ? 10 : 0;
      const quizPt = tp.quiz_passed ? 15 : 0;
      const exPt = Math.round(((t.progress_pct || 0) / 100) * 50);
      return Math.min(100, theoryPt + readPt + listPt + quizPt + exPt);
    };

    // Bookmark: prefer exact last visited unit+step, otherwise next unfinished unit in sequence
    const curBm = readTextbookBookmark(lang, settings);
    const bmTopic = curBm ? topics.find((t) => t.id === curBm.topicId) : null;
    const nextBookmark = bmTopic || topics.find((t) => calcChapterPct(t) < 90) || topics[0];
    const nextBookmarkStep = bmTopic && curBm ? curBm.step : "theory";
    const completedChaptersCount = topics.filter((t) => calcChapterPct(t) >= 85).length;

    // Group chapters by Part
    const grouped = [];
    for (const t of filtered) {
      const partName =
        t.part_title ||
        (t.track === "cefr"
          ? "Часть I · Архитектура английского предложения (A1–B1)"
          : t.track === "grammar"
          ? "Часть II · Продвинутая грамматика (Oxford B2–C1)"
          : t.track === "jku_ai"
          ? "Часть III · Университетский трек JKU AI & Academic English"
          : "Часть IV · Мои загруженные главы");
      let grp = grouped.find((g) => g.title === partName);
      if (!grp) {
        grp = { title: partName, items: [] };
        grouped.push(grp);
      }
      grp.items.push(t);
    }

    root.innerHTML = `
      <div class="page-header">
        <div>
          <h1 class="page-title">📖 Интерактивный учебник</h1>
          <p class="page-subtitle">Полноценный курс по стандартам Oxford & Cambridge: Теория → Слова → Примеры → Чтение → Аудирование → Проверка → Практика → Письмо (${completedChaptersCount} из ${topics.length} глав освоено)</p>
        </div>
        <button class="btn primary" id="open-studio-btn">${ICONS.plus} Добавить главу из PDF</button>
      </div>

      ${
        nextBookmark
          ? `
        <div class="tb-bookmark-banner">
          <div style="flex:1; min-width:220px;">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:6px;">
              <span class="tb-bm-pill">🔖 Закладка учебника</span>
              ${nextBookmark.unit_number ? `<span class="tb-bm-pill">Unit ${nextBookmark.unit_number}</span>` : ""}
              <span class="tb-bm-pill">${escapeHtml(nextBookmark.level)}</span>
              ${bmTopic ? `<span class="tb-bm-pill">📍 ${escapeHtml(STEP_LABELS[nextBookmarkStep] || "Теория")}</span>` : ""}
            </div>
            <h2 style="margin:0 0 4px; font-size:21px; letter-spacing:-0.02em;">${escapeHtml(nextBookmark.title)}</h2>
            <p style="margin:0; font-size:13.5px; opacity:0.86;">${escapeHtml(nextBookmark.subtitle)}</p>
          </div>
          <button class="btn daily-cta-btn lg" id="resume-textbook-btn">📖 ${bmTopic ? `Продолжить (${escapeHtml(STEP_LABELS[nextBookmarkStep] || "Теория")})` : "Открыть главу"} →</button>
        </div>`
          : ""
      }

      ${
        (data.weak_spots || []).length
          ? `<div class="card" style="margin-bottom:20px; border-color:rgba(255,149,0,0.38); background:var(--orange-soft);">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
                <strong style="font-size:15px;">🎯 Рекомендовано повторить по твоим ошибкам</strong>
                <span class="pill orange">Авто-подбор</span>
              </div>
              <div style="display:flex; flex-direction:column; gap:8px;">
                ${data.weak_spots
                  .slice(0, 3)
                  .map(
                    (ws) => `
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; padding:10px 13px; border-radius:13px; background:var(--bg-elevated); border:1px solid var(--border-hairline);">
                    <div style="font-size:13.5px;">
                      <span class="pill red" style="margin-right:6px;">${escapeHtml(ws.category)} (${ws.count})</span>
                      <strong>${escapeHtml(ws.remediation?.unit_label || ws.category)}</strong>
                      ${ws.remediation?.tip ? `<div style="font-size:12px; color:var(--text-secondary); margin-top:2px;">${escapeHtml(ws.remediation.tip)}</div>` : ""}
                    </div>
                    <div style="display:flex; gap:6px; flex-wrap:wrap;">
                      ${ws.remediation?.topic_id ? `<button class="chip-btn" data-ws-theory="${escapeHtml(ws.remediation.topic_id)}">📖 Теория</button>` : ""}
                      ${ws.remediation?.topic_id ? `<button class="btn primary sm" data-ws-drill="${escapeHtml(ws.remediation.topic_id)}" data-ws-mode="${escapeHtml(ws.remediation.practice_mode || "cloze")}">⚡ Закрепить</button>` : ""}
                    </div>
                  </div>`
                  )
                  .join("")}
              </div>
            </div>`
          : ""
      }

      ${
        availableExams.length
          ? `<div class="card" style="margin-bottom:20px;">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
                <div>
                  <strong style="font-size:16px;">🏆 Сквозные экзамены по уровням (Progress Tests A2 → C2)</strong>
                  <div style="font-size:12.5px; color:var(--text-secondary); margin-top:2px;">
                    Микс всех тем уровня вперемешку без подсказки главы: грамматика, перевод, лексика, чтение и аудирование. Зачёт от 80%.
                  </div>
                </div>
                <span class="pill ${passedExamsCount >= availableExams.length ? "green" : "purple"}">Сдано: ${passedExamsCount} / ${availableExams.length}</span>
              </div>
              <div class="tb-exams-grid">
                ${availableExams
                  .map((ex) => {
                    const rec = examResults[ex.id];
                    return `
                    <button type="button" class="tb-exam-tile ${rec?.passed ? "passed" : ""}" data-launch-level-exam="${escapeHtml(ex.id)}">
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; width:100%;">
                        <span style="font-weight:800; font-size:14.5px;">${ex.icon} ${escapeHtml(ex.level)}</span>
                        <span class="pill ${rec?.passed ? "green" : rec?.best_pct ? "orange" : "blue"}" style="font-size:11px;">
                          ${rec?.passed ? `✓ ${rec.best_pct}%` : rec?.best_pct ? `${rec.best_pct}%` : `${ex.questionCount} вопр.`}
                        </span>
                      </div>
                      <div style="font-size:12px; color:var(--text-secondary); text-align:left; line-height:1.35;">${escapeHtml(ex.title)}</div>
                    </button>`;
                  })
                  .join("")}
              </div>
            </div>`
          : ""
      }

      <div style="margin-bottom:20px;">
        <div class="segmented" id="track-filter">
          <button class="seg-btn ${activeTrack === "all" ? "active" : ""}" data-track="all">📚 Весь учебник (${topics.length})</button>
          <button class="seg-btn ${activeTrack === "cefr" ? "active" : ""}" data-track="cefr">📘 Часть I · A1–B1</button>
          <button class="seg-btn ${activeTrack === "grammar" ? "active" : ""}" data-track="grammar">⚡ Часть II–III · B2–C1</button>
          <button class="seg-btn ${activeTrack === "idioms" ? "active" : ""}" data-track="idioms">✨ Идиомы</button>
          <button class="seg-btn ${activeTrack === "jku_ai" ? "active" : ""}" data-track="jku_ai">🎓 JKU AI</button>
          <button class="seg-btn ${activeTrack === "vocab" ? "active" : ""}" data-track="vocab">💬 Лексика B2–C1</button>
          <button class="seg-btn ${activeTrack === "c2" ? "active" : ""}" data-track="c2">🏆 C2 Proficiency</button>
          <button class="seg-btn ${activeTrack === "custom" ? "active" : ""}" data-track="custom">📄 Мои PDF</button>
        </div>
      </div>

      ${
        grouped.length
          ? grouped
              .map(
                (grp) => `
            <div class="tb-part-section">
              <div class="tb-part-header">${escapeHtml(grp.title)}</div>
              <div class="grid-3">
                ${grp.items
                  .map((t) => {
                    const tp = tbProg[t.id] || {};
                    const chPct = calcChapterPct(t);
                    return `
                  <div class="card interactive tb-unit-card" data-topic-card="${escapeHtml(t.id)}">
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                      <span class="pill ${t.track === "c2" ? "orange" : t.track === "jku_ai" ? "indigo" : t.level === "C1" ? "purple" : "blue"}">
                        ${t.unit_number ? `Unit ${t.unit_number}` : escapeHtml(t.category)}
                      </span>
                      <div style="display:flex; gap:5px; align-items:center;">
                        <span class="pill">${escapeHtml(t.level)}</span>
                        <span style="font-size:11.5px; color:var(--text-tertiary);">~${t.reading_minutes || 4} м</span>
                      </div>
                    </div>

                    <div style="font-size:16px; font-weight:700; letter-spacing:-0.015em; line-height:1.3;">${escapeHtml(t.title)}</div>
                    <div style="font-size:13px; color:var(--text-secondary); flex:1;">${escapeHtml(t.subtitle)}</div>

                    <div class="tb-mini-checks">
                      <span class="${tp.theory_read ? "done" : ""}">${tp.theory_read ? "✓" : "○"} Теория</span>
                      <span class="${tp.reading_done ? "done" : ""}">${tp.reading_done ? "✓" : "○"} Чтение</span>
                      <span class="${tp.listening_done ? "done" : ""}">${tp.listening_done ? "✓" : "○"} Слух</span>
                      <span class="${t.completed_count >= t.exercise_count && t.exercise_count > 0 ? "done" : ""}">⌨️ ${t.completed_count}/${t.exercise_count}</span>
                      <span class="${tp.writing_done ? "done" : ""}">${tp.writing_done ? "✓" : "○"} Письмо</span>
                    </div>

                    <div>
                      <div class="progress-track">
                        <div class="progress-fill ${chPct >= 85 ? "green" : ""}" style="width:${chPct}%;"></div>
                      </div>
                    </div>
                  </div>`;
                  })
                  .join("")}
              </div>
            </div>`
              )
              .join("")
          : `<div class="card empty-card">
              <p>В этом разделе учебника пока нет глав.</p>
              <button class="btn primary sm" id="empty-upload-btn">Загрузить конспект или PDF</button>
            </div>`
      }
    `;

    root.querySelector("#open-studio-btn")?.addEventListener("click", () => navigate("studio"));
    root.querySelector("#empty-upload-btn")?.addEventListener("click", () => navigate("studio"));
    root.querySelector("#resume-textbook-btn")?.addEventListener("click", () => {
      if (nextBookmark) openChapter(nextBookmark.id, nextBookmarkStep);
    });
    root.querySelectorAll("[data-ws-theory]").forEach((btn) => {
      btn.addEventListener("click", () => openChapter(btn.getAttribute("data-ws-theory"), "theory"));
    });
    root.querySelectorAll("[data-ws-drill]").forEach((btn) => {
      btn.addEventListener("click", () =>
        navigate("practice", {
          mode: "topic",
          topicId: btn.getAttribute("data-ws-drill"),
          practiceMode: btn.getAttribute("data-ws-mode") || "cloze",
          limit: 15,
        })
      );
    });
    root.querySelectorAll("#track-filter .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeTrack = btn.getAttribute("data-track");
        draw();
      });
    });
    root.querySelectorAll("[data-topic-card]").forEach((card) => {
      card.addEventListener("click", () => {
        const tid = card.getAttribute("data-topic-card");
        const step = curBm && curBm.topicId === tid ? curBm.step : "theory";
        openChapter(tid, step);
      });
    });
    root.querySelectorAll("[data-launch-level-exam]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const eid = btn.getAttribute("data-launch-level-exam");
        const found = LEVEL_EXAMS_CONFIG.find((x) => x.id === eid);
        if (!found) return;
        stopListeningAudio();
        activeExamCfg = found;
        await draw();
        scrollTopNow();
      });
    });
  }

  await draw();
}
