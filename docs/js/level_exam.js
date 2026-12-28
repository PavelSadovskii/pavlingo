// CEFR Level Mastery Exam Engine (A2, B1, B2, C1, JKU Uni, C2)
// Builds a randomized mixed exam across ALL units of a level without revealing which unit
// each question came from, scores >= 80% as Certified Mastery, and builds a targeted Gap-Closure Plan.

import { api } from "./api.js";
import { playDialogueSequence, speakText, stopSpeaking } from "./speech.js";
import { syncWidgetToGist } from "./widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function shuffle(arr) {
  const out = [...arr];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

export const LEVEL_EXAMS_CONFIG = [
  {
    id: "exam_a2",
    level: "A2",
    levelsMatch: ["A1", "A2"],
    afterPartPrefix: "Часть I",
    title: "Контрольный экзамен A1–A2",
    subtitle: "Сквозная проверка базы: времена, сравнения, количество, планы и базовые фразовые глаголы",
    icon: "🎯",
    passPct: 80,
    questionCount: 16,
  },
  {
    id: "exam_b1",
    level: "B1",
    levelsMatch: ["B1"],
    afterPartPrefix: "Часть I",
    title: "Экзамен уровня B1 (Intermediate)",
    subtitle: "Микс всех тем B1: Present Perfect vs Past, Continuous, модальные, артикли, предлоги и идиомы",
    icon: "🏅",
    passPct: 80,
    questionCount: 20,
  },
  {
    id: "exam_b2",
    level: "B2",
    levelsMatch: ["B2"],
    afterPartPrefix: "Часть II",
    title: "Экзамен уровня B2 (Upper-Intermediate)",
    subtitle: "Микс всех тем B2: Passive, Causative, Gerund/Infinitive, Conditionals, Relative Clauses, связки и лексика",
    icon: "🥇",
    passPct: 80,
    questionCount: 20,
  },
  {
    id: "exam_c1",
    level: "C1",
    levelsMatch: ["C1"],
    afterPartPrefix: "Часть III",
    title: "Экзамен уровня C1 (Advanced)",
    subtitle: "Инверсия, Cleft Sentences, Subjunctive, Reported Speech, Hedging, коллокации и деловая лексика C1",
    icon: "🎓",
    passPct: 80,
    questionCount: 20,
  },
  {
    id: "exam_uni",
    level: "Uni",
    levelsMatch: ["Uni"],
    afterPartPrefix: "Часть IV",
    title: "Академический экзамен JKU AI & STEM",
    subtitle: "AI/ML, Linear Algebra, Statistics, Algorithms & Academic English вперемешку",
    icon: "🔬",
    passPct: 80,
    questionCount: 18,
  },
  {
    id: "exam_c2",
    level: "C2",
    levelsMatch: ["C2"],
    afterPartPrefix: "Часть VI",
    title: "Финальный экзамен C2 (Proficiency)",
    subtitle: "Эллипсис, Fronting, продвинутая инверсия, дипломатичная модальность и риторика C2",
    icon: "👑",
    passPct: 80,
    questionCount: 20,
  },
];

export function loadLevelExamResults(settings = {}) {
  try {
    return JSON.parse(settings?.level_exams_json || "{}") || {};
  } catch (_) {
    return {};
  }
}

async function saveLevelExamResult(settings, examId, record) {
  const cur = loadLevelExamResults(settings);
  const prev = cur[examId] || {};
  cur[examId] = {
    passed: Boolean(prev.passed || record.passed),
    best_pct: Math.max(Number(prev.best_pct || 0), Number(record.pct || 0)),
    last_pct: Number(record.pct || 0),
    attempts: Number(prev.attempts || 0) + 1,
    last_date: new Date().toISOString().slice(0, 10),
    weak_topics: record.weak_topics || [],
  };
  const json = JSON.stringify(cur);
  settings.level_exams_json = json;
  await api.saveSettings({ level_exams_json: json });
  return cur;
}

const DISTRACTOR_GROUPS = [
  ["do", "does", "did", "is", "are", "was", "were", "have", "has", "had"],
  ["in", "on", "at", "to", "for", "with", "of", "by", "from", "into", "over", "about"],
  ["a", "an", "the", "some", "any", "much", "many", "few", "little"],
  ["must", "should", "might", "could", "would", "can", "cannot", "need", "will"],
  ["which", "that", "who", "whose", "where", "when", "whether", "what"],
  ["although", "despite", "whereas", "however", "moreover", "since", "unless", "until", "because"],
];

function makeClozeDistractors(answer, poolAnswers = []) {
  const clean = String(answer || "").trim();
  const low = clean.toLowerCase();
  const cap = /^[A-Z]/.test(clean);
  const out = [];
  const add = (w) => {
    let c = String(w || "").trim();
    if (!c) return;
    c = cap ? c[0].toUpperCase() + c.slice(1) : c.toLowerCase();
    if (c.toLowerCase() === low || out.some((x) => x.toLowerCase() === c.toLowerCase())) return;
    out.push(c);
  };

  for (const grp of DISTRACTOR_GROUPS) {
    if (grp.includes(low)) {
      for (const cand of shuffle(grp)) {
        add(cand);
        if (out.length >= 3) break;
      }
    }
  }
  if (out.length < 3 && /^[a-z]+$/i.test(low) && low.length >= 4) {
    if (low.endsWith("ing")) {
      const s = low.slice(0, -3);
      add(s); add(`${s}ed`); add(`to ${s}`);
    } else if (low.endsWith("ed")) {
      const s = low.endsWith("ied") ? `${low.slice(0, -3)}y` : low.slice(0, -2);
      add(s); add(`${s}ing`); add(`${s}s`);
    } else if (low.endsWith("s") && !low.endsWith("ss")) {
      const s = low.endsWith("ies") ? `${low.slice(0, -3)}y` : low.slice(0, -1);
      add(s); add(`${s}ed`); add(`${s}ing`);
    } else {
      add(`${low}s`); add(`${low}ed`); add(`${low}ing`);
    }
  }
  for (const cand of shuffle(poolAnswers)) {
    if (out.length >= 3) break;
    add(cand);
  }
  for (const fb of ["would", "have", "being", "does"]) {
    if (out.length >= 3) break;
    add(fb);
  }
  return out.slice(0, 3);
}

/**
 * Mounts an interactive randomized CEFR Level Mastery Exam inside `container`.
 */
export async function mountLevelExam(container, { examCfg, topicsForLevel = [], lang = "en", settings = {}, onExit, onOpenTopic, onStatsChanged, toast = () => {} }) {
  container.innerHTML = `<div class="loading-state"><div class="spinner"></div><p>Формируем экзамен уровня ${escapeHtml(examCfg.level)} (перемешиваем темы)...</p></div>`;

  // Load full topic details (exercises, chapter reading/listening/mistakes, unit_vocab) for all units of this level
  const detailedTopics = (
    await Promise.all(
      topicsForLevel.map(async (t) => {
        try {
          return await api.getTopicDetail(t.id);
        } catch (_) {
          return null;
        }
      })
    )
  ).filter(Boolean);

  if (!detailedTopics.length) {
    container.innerHTML = `<div class="card empty-card"><p>Не удалось загрузить темы для экзамена.</p><button class="btn primary" id="ex-err-back">← Назад</button></div>`;
    container.querySelector("#ex-err-back")?.addEventListener("click", () => onExit && onExit());
    return () => {};
  }

  // Build mixed question pools across ALL units of this level (unit name is hidden during exam!)
  const allClozePool = [];
  const allTypingPool = [];
  const allTrapPool = [];
  const allReadingPool = [];
  const allListeningPool = [];
  const allVocabPool = [];
  const allClozeAnswers = [];

  for (const t of detailedTopics) {
    const ch = t.chapter || {};
    for (const ex of t.exercises || []) {
      if (ex.cloze_sentence && ex.cloze_answer) {
        allClozeAnswers.push(ex.cloze_answer);
        allClozePool.push({ ex, topic: t });
      }
      allTypingPool.push({ ex, topic: t });
    }
    for (const cm of ch.common_mistakes || []) {
      if (cm?.right && cm?.wrong) allTrapPool.push({ cm, topic: t });
    }
    if (ch.reading?.questions?.length && ch.reading?.paragraphs?.length) {
      for (const q of ch.reading.questions) {
        allReadingPool.push({ reading: ch.reading, q, topic: t });
      }
    }
    if (ch.listening?.questions?.length && ch.listening?.turns?.length) {
      for (const q of ch.listening.questions) {
        allListeningPool.push({ listening: ch.listening, q, topic: t });
      }
    }
    for (const v of t.unit_vocab || []) {
      if (v.term && v.translation_ru) allVocabPool.push({ v, topic: t });
    }
  }

  const questions = [];
  const usedExIds = new Set();

  // 1) 6 Grammar Cloze MC across all units
  for (const { ex, topic } of shuffle(allClozePool)) {
    if (questions.length >= 6) break;
    usedExIds.add(ex.id);
    const opts = shuffle([ex.cloze_answer, ...makeClozeDistractors(ex.cloze_answer, allClozeAnswers)]);
    questions.push({
      kind: "mc",
      sectionLabel: "Грамматика в контексте",
      topicId: topic.id,
      topicTitle: topic.title,
      errorCategory: ex.error_category || "Грамматика",
      prompt: ex.cloze_sentence,
      subPrompt: `Перевод: ${ex.prompt_ru}`,
      options: opts,
      correctIdx: opts.indexOf(ex.cloze_answer),
      explanation: `${ex.explanation_ru || ex.hint || ""} Полная фраза: «${ex.target_text}».`,
      audioText: ex.target_text,
    });
  }

  // 2) 3 Error-Spotting (Common Mistakes)
  let trapCount = 0;
  for (const { cm, topic } of shuffle(allTrapPool)) {
    if (trapCount >= 3) break;
    const pair = Math.random() < 0.5 ? [cm.right, cm.wrong] : [cm.wrong, cm.right];
    questions.push({
      kind: "mc",
      sectionLabel: "Поиск ошибки (Trap Spotter)",
      topicId: topic.id,
      topicTitle: topic.title,
      errorCategory: "Грамматика",
      prompt: "Выберите грамматически правильный и естественный вариант:",
      subPrompt: "",
      options: pair,
      correctIdx: pair.indexOf(cm.right),
      explanation: cm.why || `Правильно: «${cm.right}».`,
      audioText: cm.right,
    });
    trapCount++;
  }

  // 3) 4 Vocabulary in Context / Meaning Choice
  let vocCount = 0;
  for (const { v, topic } of shuffle(allVocabPool)) {
    if (vocCount >= 4) break;
    const others = shuffle(allVocabPool.filter((x) => x.v.term !== v.term)).slice(0, 3);
    if (others.length < 3) break;
    const opts = shuffle([v.term, ...others.map((o) => o.v.term)]);
    questions.push({
      kind: "mc",
      sectionLabel: "Лексика уровня",
      topicId: topic.id,
      topicTitle: topic.title,
      errorCategory: "Лексика",
      prompt: `Какое слово/выражение означает: «${v.translation_ru}»?`,
      subPrompt: v.example_ru ? `Контекст: ${v.example_ru}` : "",
      options: opts,
      correctIdx: opts.indexOf(v.term),
      explanation: `${v.term} — ${v.translation_ru}.${v.example_target ? ` Пример: «${v.example_target}».` : ""}`,
      audioText: v.example_target || v.term,
    });
    vocCount++;
  }

  // 4) 1 Reading Comprehension + 1 Listening Comprehension (if available)
  const rPick = shuffle(allReadingPool)[0];
  if (rPick) {
    questions.push({
      kind: "reading_mc",
      sectionLabel: "📰 Чтение (Reading)",
      topicId: rPick.topic.id,
      topicTitle: rPick.topic.title,
      errorCategory: "Понимание текста",
      readingTitle: rPick.reading.title,
      paragraphs: rPick.reading.paragraphs,
      prompt: rPick.q.question,
      options: rPick.q.options,
      correctIdx: rPick.q.correct_idx,
      explanation: rPick.q.explanation_ru || "",
    });
  }

  const lPick = shuffle(allListeningPool)[0];
  if (lPick) {
    questions.push({
      kind: "listening_mc",
      sectionLabel: "🎧 Аудирование (Listening)",
      topicId: lPick.topic.id,
      topicTitle: lPick.topic.title,
      errorCategory: "Аудирование",
      listening: lPick.listening,
      prompt: lPick.q.question,
      options: lPick.q.options,
      correctIdx: lPick.q.correct_idx,
      explanation: lPick.q.explanation_ru || "",
    });
  }

  // 5) Fill remaining slots up to examCfg.questionCount with Active Translation (Typing!)
  const typingTarget = Math.max(4, (examCfg.questionCount || 18) - questions.length);
  let typCount = 0;
  for (const { ex, topic } of shuffle(allTypingPool)) {
    if (typCount >= typingTarget) break;
    if (usedExIds.has(ex.id)) continue;
    usedExIds.add(ex.id);
    questions.push({
      kind: "typing",
      sectionLabel: "⌨️ Активный перевод (RU → EN)",
      topicId: topic.id,
      topicTitle: topic.title,
      errorCategory: ex.error_category || "Грамматика",
      ex,
      prompt: ex.prompt_ru,
      subPrompt: "Напишите полный перевод без подсказки темы главы:",
      audioText: ex.target_text,
    });
    typCount++;
  }

  const examQueue = shuffle(questions);
  let qIdx = 0;
  let currentAnswer = null; // { isCorrect, chosenIdx, userText, evalRes }
  const results = []; // { q, isCorrect, category }
  let listeningPlaying = false;
  let listeningShowScript = false;
  let dialogueCtrl = null;

  const stopAudio = () => {
    if (dialogueCtrl) {
      dialogueCtrl.stop();
      dialogueCtrl = null;
    }
    listeningPlaying = false;
    stopSpeaking();
  };

  async function finishExam() {
    stopAudio();
    const total = results.length;
    const correct = results.filter((r) => r.isCorrect).length;
    const pct = total ? Math.round((correct / total) * 100) : 0;
    const passed = pct >= (examCfg.passPct || 80);

    // Aggregate weak topics & error categories
    const weakTopicMap = new Map();
    const weakCatMap = new Map();
    for (const r of results) {
      if (!r.isCorrect) {
        const prevT = weakTopicMap.get(r.q.topicId) || { id: r.q.topicId, title: r.q.topicTitle, count: 0 };
        prevT.count++;
        weakTopicMap.set(r.q.topicId, prevT);
        const cat = r.category || r.q.errorCategory || "Грамматика";
        weakCatMap.set(cat, (weakCatMap.get(cat) || 0) + 1);
      }
    }
    const weakTopics = [...weakTopicMap.values()].sort((a, b) => b.count - a.count);
    const weakCats = [...weakCatMap.entries()].sort((a, b) => b[1] - a[1]);

    await saveLevelExamResult(settings, examCfg.id, {
      passed,
      pct,
      weak_topics: weakTopics.map((w) => w.id),
    });
    await api.logActivity({ language_code: lang, xp: passed ? 60 : 25, drills: total, minutes: 8 }).catch(() => {});
    syncWidgetToGist(lang).catch(() => {});
    if (onStatsChanged) onStatsChanged();

    container.innerHTML = `
      <div class="card tb-section" style="text-align:center; max-width:780px; margin:0 auto;">
        <div style="font-size:52px; margin-bottom:8px;">${passed ? "🏆" : "📋"}</div>
        <div style="display:flex; justify-content:center; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
          <span class="pill ${passed ? "green" : "orange"}">${passed ? `✓ Уровень ${escapeHtml(examCfg.level)} подтверждён!` : `Нужно ≥ ${examCfg.passPct}% для зачёта`}</span>
          <span class="pill blue">Результат: ${correct} / ${total} (${pct}%)</span>
        </div>
        <h2 style="margin:0 0 8px; font-size:24px; letter-spacing:-0.02em;">${escapeHtml(examCfg.title)}</h2>
        <p style="margin:0 0 18px; font-size:14.5px; color:var(--text-secondary); line-height:1.5;">
          ${
            passed
              ? "Отлично! Вы уверенно применяете грамматику, лексику, чтение и аудирование этого уровня даже вперемешку без подсказок."
              : "Хорошая тренировка! Экзамен показал, какие именно темы выветрились — закройте слабые главы ниже и пересдайте на новый вариант."
          }
        </p>

        ${
          weakCats.length
            ? `<div style="text-align:left; padding:14px 16px; border-radius:16px; background:var(--bg-canvas); border:1px solid var(--border-hairline); margin-bottom:14px;">
                <div style="font-size:12.5px; font-weight:700; color:var(--text-tertiary); text-transform:uppercase; margin-bottom:8px;">📊 Профиль ошибок в экзамене</div>
                <div style="display:flex; gap:7px; flex-wrap:wrap;">
                  ${weakCats.map(([cat, cnt]) => `<span class="pill orange">${escapeHtml(cat)}: ${cnt}</span>`).join("")}
                </div>
              </div>`
            : ""
        }

        ${
          weakTopics.length
            ? `<div style="text-align:left; padding:14px 16px; border-radius:16px; background:var(--orange-soft); border:1px solid var(--border-hairline); margin-bottom:18px;">
                <div style="font-size:13px; font-weight:700; margin-bottom:10px;">🎯 План закрытия пробелов (куда вернуться в учебнике):</div>
                <div style="display:flex; flex-direction:column; gap:8px;">
                  ${weakTopics
                    .map(
                      (wt) => `
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; padding:10px 12px; border-radius:12px; background:var(--bg-elevated);">
                      <div>
                        <strong style="font-size:14px;">${escapeHtml(wt.title)}</strong>
                        <div style="font-size:12px; color:var(--text-secondary);">Ошибок в экзамене: ${wt.count}</div>
                      </div>
                      <button type="button" class="btn secondary sm" data-exam-open-topic="${escapeHtml(wt.id)}">📖 Повторить главу</button>
                    </div>`
                    )
                    .join("")}
                </div>
              </div>`
            : `<div style="padding:14px; border-radius:14px; background:var(--green-soft); margin-bottom:18px; font-weight:600;">🎉 100% точность — ни одного слабого места на этом уровне!</div>`
        }

        <div style="display:flex; justify-content:center; gap:10px; flex-wrap:wrap;">
          <button type="button" class="btn primary lg" id="exam-retake-btn">🔀 Новый вариант экзамена</button>
          <button type="button" class="btn secondary lg" id="exam-exit-btn">← К оглавлению учебника</button>
        </div>
      </div>`;

    container.querySelectorAll("[data-exam-open-topic]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const tid = btn.getAttribute("data-exam-open-topic");
        if (onOpenTopic) onOpenTopic(tid);
      });
    });
    container.querySelector("#exam-retake-btn")?.addEventListener("click", () => {
      mountLevelExam(container, { examCfg, topicsForLevel, lang, settings, onExit, onOpenTopic, onStatsChanged, toast });
    });
    container.querySelector("#exam-exit-btn")?.addEventListener("click", () => onExit && onExit());
  }

  function render() {
    if (qIdx >= examQueue.length) {
      finishExam();
      return;
    }
    const q = examQueue[qIdx];
    const pct = Math.round((qIdx / examQueue.length) * 100);
    const liveCorrect = results.filter((r) => r.isCorrect).length;

    let bodyHtml = "";
    if (q.kind === "reading_mc") {
      bodyHtml = `
        <div class="exam-passage-box">
          <div style="font-size:13px; font-weight:800; color:var(--accent); margin-bottom:8px;">📰 ${escapeHtml(q.readingTitle)}</div>
          ${(q.paragraphs || []).map((p) => `<p style="margin:0 0 8px; font-size:14px; line-height:1.58;">${escapeHtml(p.en)}</p>`).join("")}
        </div>
        <div style="font-size:16px; font-weight:700; margin:14px 0 10px; line-height:1.4;">${escapeHtml(q.prompt)}</div>
        <div class="qz-choice-grid">
          ${q.options
            .map((opt, oIdx) => {
              let cls = "dq-choice-btn";
              if (currentAnswer) {
                if (oIdx === q.correctIdx) cls += " correct";
                else if (currentAnswer.chosenIdx === oIdx) cls += " wrong";
              }
              return `<button type="button" class="${cls}" data-exam-opt="${oIdx}" ${currentAnswer ? "disabled" : ""}><span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span><span>${escapeHtml(opt)}</span></button>`;
            })
            .join("")}
        </div>`;
    } else if (q.kind === "listening_mc") {
      const lst = q.listening;
      bodyHtml = `
        <div class="exam-audio-box">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:8px;">
            <div>
              <strong style="font-size:15px;">🎧 ${escapeHtml(lst.title)}</strong>
              <div style="font-size:12.5px; color:var(--text-secondary); margin-top:2px;">${escapeHtml(lst.context_ru || "Прослушайте диалог и ответьте на вопрос.")}</div>
            </div>
            <div style="display:flex; gap:6px; flex-wrap:wrap;">
              <button type="button" class="btn primary sm" id="exam-play-dialogue">${listeningPlaying ? "⏹ Стоп" : "▶ Слушать диалог (2 голоса)"}</button>
              <button type="button" class="btn secondary sm" id="exam-toggle-script">${listeningShowScript ? "🙈 Скрыть скрипт" : "📄 Скрипт"}</button>
            </div>
          </div>
          ${
            listeningShowScript
              ? `<div style="margin-top:10px; display:flex; flex-direction:column; gap:6px; max-height:220px; overflow-y:auto; padding-top:8px; border-top:1px solid var(--border-hairline);">
                  ${(lst.turns || [])
                    .map((tr) => {
                      const sp = (lst.speakers || []).find((s) => s.id === tr.speaker);
                      return `<div style="font-size:13px; line-height:1.45;"><strong>${escapeHtml(sp?.name || tr.speaker)}:</strong> ${escapeHtml(tr.text)}</div>`;
                    })
                    .join("")}
                </div>`
              : ""
          }
        </div>
        <div style="font-size:16px; font-weight:700; margin:14px 0 10px; line-height:1.4;">${escapeHtml(q.prompt)}</div>
        <div class="qz-choice-grid">
          ${q.options
            .map((opt, oIdx) => {
              let cls = "dq-choice-btn";
              if (currentAnswer) {
                if (oIdx === q.correctIdx) cls += " correct";
                else if (currentAnswer.chosenIdx === oIdx) cls += " wrong";
              }
              return `<button type="button" class="${cls}" data-exam-opt="${oIdx}" ${currentAnswer ? "disabled" : ""}><span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span><span>${escapeHtml(opt)}</span></button>`;
            })
            .join("")}
        </div>`;
    } else if (q.kind === "typing") {
      bodyHtml = `
        <div class="qz-prompt-block">
          <div style="font-size:12px; font-weight:700; color:var(--text-tertiary); text-transform:uppercase; margin-bottom:6px;">${escapeHtml(q.subPrompt)}</div>
          <div class="qz-prompt-main" style="font-size:20px; line-height:1.4;">${escapeHtml(q.prompt)}</div>
        </div>
        <form id="exam-typing-form" style="margin-top:14px;">
          <textarea class="answer-textarea" id="exam-typing-input" style="min-height:84px; font-size:16px;" placeholder="Введите перевод на английском..." ${currentAnswer ? "readonly" : ""}>${escapeHtml(currentAnswer?.userText || "")}</textarea>
          ${!currentAnswer ? `<div style="display:flex; justify-content:flex-end; margin-top:10px;"><button type="submit" class="btn primary lg">Проверить ответ</button></div>` : ""}
        </form>`;
    } else {
      bodyHtml = `
        <div class="qz-prompt-block">
          <div class="qz-prompt-main" style="font-size:19px; line-height:1.42;">${escapeHtml(q.prompt)}</div>
          ${q.subPrompt ? `<div class="qz-example-sub">${escapeHtml(q.subPrompt)}</div>` : ""}
        </div>
        <div class="qz-choice-grid">
          ${q.options
            .map((opt, oIdx) => {
              let cls = "dq-choice-btn";
              if (currentAnswer) {
                if (oIdx === q.correctIdx) cls += " correct";
                else if (currentAnswer.chosenIdx === oIdx) cls += " wrong";
              }
              return `<button type="button" class="${cls}" data-exam-opt="${oIdx}" ${currentAnswer ? "disabled" : ""}><span class="dq-choice-num">${String.fromCharCode(65 + oIdx)}</span><span>${escapeHtml(opt)}</span></button>`;
            })
            .join("")}
        </div>`;
    }

    container.innerHTML = `
      <div class="card tb-section" style="max-width:820px; margin:0 auto;">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
          <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
            <button type="button" class="btn ghost sm" id="exam-abort-btn" style="padding-left:0;">← Выйти</button>
            <span class="pill purple">${examCfg.icon} ${escapeHtml(examCfg.title)}</span>
            <span class="pill blue">${escapeHtml(q.sectionLabel)}</span>
          </div>
          <div style="display:flex; gap:8px; align-items:center;">
            <span class="pill green">✓ ${liveCorrect}</span>
            <strong style="font-size:13.5px; color:var(--text-secondary); font-variant-numeric:tabular-nums;">${qIdx + 1} / ${examQueue.length}</strong>
          </div>
        </div>
        <div class="progress-track" style="margin-bottom:16px;">
          <div class="progress-fill" style="width:${pct}%;"></div>
        </div>

        ${bodyHtml}

        ${
          currentAnswer
            ? `<div class="qz-feedback ${currentAnswer.isCorrect ? "ok" : "err"}" style="margin-top:16px;">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:8px;">
                  <div>
                    <strong>${currentAnswer.isCorrect ? "✅ Верно!" : "❌ Ошибка"}</strong>
                    ${currentAnswer.evalRes?.inferred_category && !currentAnswer.isCorrect ? `<span class="pill orange" style="margin-left:6px;">${escapeHtml(currentAnswer.evalRes.inferred_category)}</span>` : ""}
                  </div>
                  <button type="button" class="btn primary" id="exam-next-btn">${qIdx + 1 >= examQueue.length ? "Завершить экзамен →" : "Далее →"}</button>
                </div>
                ${
                  currentAnswer.evalRes?.matched_target
                    ? `<div style="font-size:14.5px; margin-bottom:4px;"><strong>Эталон:</strong> ${escapeHtml(currentAnswer.evalRes.matched_target)}</div>`
                    : ""
                }
                <div style="font-size:13px; color:var(--text-secondary); line-height:1.45;">
                  ${escapeHtml(currentAnswer.evalRes?.explanation_ru || q.explanation || "")}
                </div>
                <div style="font-size:12px; color:var(--text-tertiary); margin-top:6px;">
                  📚 Глава источника: <strong>${escapeHtml(q.topicTitle)}</strong>
                </div>
              </div>`
            : ""
        }
      </div>`;

    container.querySelector("#exam-abort-btn")?.addEventListener("click", () => {
      stopAudio();
      if (onExit) onExit();
    });

    container.querySelector("#exam-play-dialogue")?.addEventListener("click", () => {
      if (listeningPlaying) {
        stopAudio();
        render();
        return;
      }
      listeningPlaying = true;
      render();
      dialogueCtrl = playDialogueSequence(q.listening.turns, q.listening.speakers, {
        lang,
        rate: Number(settings.tts_rate || 1.0),
        onComplete: () => {
          listeningPlaying = false;
          dialogueCtrl = null;
          render();
        },
      });
    });

    container.querySelector("#exam-toggle-script")?.addEventListener("click", () => {
      listeningShowScript = !listeningShowScript;
      render();
    });

    container.querySelectorAll("[data-exam-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (currentAnswer) return;
        const oIdx = Number(btn.getAttribute("data-exam-opt"));
        const isCorrect = oIdx === q.correctIdx;
        currentAnswer = { isCorrect, chosenIdx: oIdx };
        results.push({ q, isCorrect, category: q.errorCategory });
        if (q.audioText) speakText(q.audioText, { lang: lang === "de" ? "de-DE" : "en-US" });
        render();
      });
    });

    container.querySelector("#exam-typing-form")?.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (currentAnswer) return;
      const input = container.querySelector("#exam-typing-input");
      const userText = (input?.value || "").trim();
      if (!userText) return;
      const evalRes = await api.checkAnswer({
        exercise_id: q.ex.id,
        user_answer: userText,
        mode: "typing",
        log_error: true,
      });
      const isCorrect = Boolean(evalRes?.is_correct);
      currentAnswer = { isCorrect, userText, evalRes };
      results.push({ q, isCorrect, category: evalRes?.inferred_category || q.errorCategory });
      render();
    });

    container.querySelector("#exam-next-btn")?.addEventListener("click", () => {
      stopAudio();
      qIdx++;
      currentAnswer = null;
      listeningShowScript = false;
      render();
      window.scrollTo(0, 0);
    });
  }

  render();
  return () => stopAudio();
}
