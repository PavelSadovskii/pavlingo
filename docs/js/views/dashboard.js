import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { openSrsWarmupModal } from "../srs_warmup.js";
import { buildScriptableSyncUrl, syncWidgetToGist, updateAppBadge } from "../widget_sync.js";
import { readTextbookBookmark, STEP_LABELS } from "./courses.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

const GOAL_PRESETS = [
  {
    id: "full_textbook",
    label: "🏆 Весь учебник до C2 (30 юнитов)",
    title: "Пройти весь учебник (A1 → C2 & JKU AI)",
    goal_target_level: "C2",
    daily_quest_target: "30",
    goal_target_hours: "80",
    goal_target_words: "642",
    goal_target_topics: "30",
    goal_target_drills: "1200",
  },
  {
    id: "b2_milestone",
    label: "⚡ Уверенный B2 (13 юнитов)",
    title: "Пройти Части I–II учебника (A1 → B2)",
    goal_target_level: "B2",
    daily_quest_target: "25",
    goal_target_hours: "35",
    goal_target_words: "220",
    goal_target_topics: "13",
    goal_target_drills: "600",
  },
  {
    id: "jku_intensive",
    label: "🎓 C1 + JKU AI (22 юнита)",
    title: "Уверенный C1 и университетский трек JKU AI",
    goal_target_level: "C1+",
    daily_quest_target: "30",
    goal_target_hours: "60",
    goal_target_words: "480",
    goal_target_topics: "22",
    goal_target_drills: "1000",
  },
];

const CEFR_ORDER = ["A1", "A2", "B1", "B2", "C1", "C1+", "C2"];

function computeLevelProgressPct(currentLevel, targetLevel, unitsPct) {
  const curIdx = Math.max(0, CEFR_ORDER.indexOf(currentLevel || "A1"));
  const tgtIdx = Math.max(1, CEFR_ORDER.indexOf(targetLevel || "C1+"));
  if (curIdx >= tgtIdx) return 100;
  return Math.max(Math.round((curIdx / tgtIdx) * 100), Math.min(99, unitsPct || 0));
}

export function renderDashboard(root, ctx) {
  const { data, navigate, refresh, toast } = ctx;
  const { streak, today, weekly, stats, topics, settings, language } = data;
  const gp = data.goal_progress || {
    title: settings.goal_title || "Пройти весь учебник (A1 → C1+ & JKU AI)",
    current_level: "A1",
    target_level: settings.goal_target_level || "C1+",
    deadline: settings.goal_deadline || "",
    days_to_deadline: null,
    est_daily_minutes_needed: null,
    daily_done: (today.drills_completed || 0) + (today.words_reviewed || 0) + (today.speaking_turns || 0),
    daily_target: Number(settings.daily_quest_target || 30),
    daily_remaining: Math.max(0, Number(settings.daily_quest_target || 30) - ((today.drills_completed || 0) + (today.words_reviewed || 0))),
    daily_pct: 0,
    practiced_today: false,
    daily_completed: false,
    hours_done: 0, hours_target: 60, hours_left: 60, hours_pct: 0,
    words_done: stats.vocab_mastered || 0, words_target: stats.vocab_total || 286, words_left: stats.vocab_total || 286, words_pct: 0,
    idioms_done: 0, idioms_total: 0, idioms_left: 0, idioms_pct: 0,
    collocations_done: 0, collocations_total: 0, collocations_left: 0, collocations_pct: 0,
    topics_done: 0, topics_target: Math.max(1, topics.length), topics_left: topics.length, topics_pct: 0,
    units_done: 0, units_total: Math.max(1, topics.length), units_left: topics.length, units_pct: 0,
    parts_progress: [],
    next_unit: null,
    drills_done: 0, drills_target: 1000, drills_left: 1000, drills_pct: 0,
    overall_pct: 0,
  };
  const levelPct = computeLevelProgressPct(gp.current_level, gp.target_level, gp.units_pct);
  const partsLeft = (gp.parts_progress || []).filter((p) => p.done < p.total).length;
  const savedTbBm = readTextbookBookmark(language, settings);
  const savedTbTopic = savedTbBm ? topics.find((t) => t.id === savedTbBm.topicId) : null;
  const fallbackNextTopic = gp.next_unit ? topics.find((t) => t.id === gp.next_unit.id) : null;
  const resumeUnit = savedTbTopic
    ? {
        id: savedTbTopic.id,
        unit_number: savedTbTopic.unit_number,
        title: savedTbTopic.title,
        level: savedTbTopic.level || "",
        step: savedTbBm.step || "theory",
      }
    : gp.next_unit
    ? {
        ...gp.next_unit,
        level: fallbackNextTopic?.level || gp.next_unit.level || "",
        step: "theory",
      }
    : null;

  updateAppBadge(gp);

  const goalXp = Number(settings.daily_goal_xp || 60);
  const xpPct = Math.min(100, Math.round(((today.xp || 0) / goalXp) * 100));
  const ringDash = 100.5;
  const ringOffset = ringDash - (ringDash * xpPct) / 100;

  const jkuTopics = topics.filter((t) => t.track === "jku_ai");
  const grammarTopics = topics.filter((t) => t.track === "grammar");
  const cefrTopics = topics.filter((t) => t.track === "cefr");
  const maxWeeklyXp = Math.max(20, ...weekly.map((w) => w.xp));
  const langLabel = language === "de" ? "Deutsch (DE)" : "English (EN)";

  const dayMinCredit = gp.daily_min_credit || Math.min(15, gp.daily_target || 30);
  const isDayCredited = Boolean(gp.day_credited || gp.daily_completed || (gp.daily_done || 0) >= dayMinCredit);
  const tbAllDone = gp.units_left === 0 && gp.units_total > 0;
  const stepLabel = resumeUnit ? STEP_LABELS[resumeUnit.step] || "Теория" : "";
  const tbHeroBadge = tbAllDone
    ? `🏆 Учебник пройден · Уровень ${escapeHtml(gp.target_level || "C2")}`
    : savedTbTopic
    ? `📖 Учебник · ${escapeHtml(gp.current_level || "A1")} → ${escapeHtml(gp.target_level || "C2")} · Шаг: ${escapeHtml(stepLabel)}`
    : `📖 Учебник · ${escapeHtml(gp.current_level || "A1")} → ${escapeHtml(gp.target_level || "C2")}`;
  const tbHeroTitle = tbAllDone
    ? `Все ${gp.units_total} глав учебника пройдены!`
    : resumeUnit
    ? `Продолжить учебник · Unit ${resumeUnit.unit_number || ""}`
    : "Продолжить учебник";
  const unitsWord = gp.units_left === 1 ? "юнит" : gp.units_left >= 2 && gp.units_left <= 4 ? "юнита" : "юнитов";
  const tbHeroDesc = tbAllDone
    ? `Отличный результат! Можно закреплять лексику (SRS), идиомы, эссе и свободный разговор с AI.`
    : resumeUnit
    ? `<strong>${escapeHtml(resumeUnit.title)}</strong>${resumeUnit.level ? ` (${escapeHtml(resumeUnit.level)})` : ""} — осталось ${gp.units_left} ${unitsWord} (~${gp.hours_left} ч) до уровня ${escapeHtml(gp.target_level || "C2")}.`
    : `Последовательный курс от базы до ${escapeHtml(gp.target_level || "C2")}: теория, примеры, проверка и практика.`;
  const tbHeroCta = resumeUnit
    ? `📖 Продолжить → Unit ${resumeUnit.unit_number || ""}${savedTbTopic ? ` (${escapeHtml(stepLabel)})` : ""}`
    : "📖 Открыть учебник";

  const dailyStripState = isDayCredited ? "credited" : gp.practiced_today ? "active" : "remind";
  const dailyStripText = gp.daily_completed
    ? `✅ <strong>План дня закрыт:</strong> ${gp.daily_done}/${gp.daily_target} заданий · 🔥 ${streak} дн.`
    : isDayCredited
    ? `✅ <strong>День засчитан:</strong> ${gp.daily_done}/${gp.daily_target} заданий · 🔥 ${streak} дн.`
    : gp.practiced_today
    ? `⚡ <strong>Ежедневные задания:</strong> ${gp.daily_done}/${dayMinCredit} до зачёта дня (цель ${gp.daily_target})`
    : `🎯 <strong>Ежедневные задания:</strong> 0/${dayMinCredit} до зачёта дня (цель ${gp.daily_target})${streak > 0 ? ` · 🔥 ${streak} дн.` : ""}`;
  const dailyQuickLabel = gp.daily_completed
    ? "⚡ +10 бонус"
    : gp.practiced_today
    ? `▶ Микс (${gp.daily_remaining} ост.)`
    : "▶ Ежедневный микс";

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Привет! Готов к практике?</h1>
        <p class="page-subtitle">Активный язык: <strong>${langLabel}</strong> • Сегодня: ${gp.daily_done} заданий (${today.xp || 0} XP)</p>
      </div>
      <div class="hero-metrics">
        <div class="streak-pill" title="Дней практики подряд">
          <span>🔥</span>
          <span>${streak} ${streak === 1 ? "день" : streak >= 2 && streak <= 4 ? "дня" : "дней"}</span>
        </div>
        <div class="xp-ring-pill" title="Дневная цель XP">
          <svg width="26" height="26" viewBox="0 0 36 36">
            <circle cx="18" cy="18" r="16" fill="none" stroke="var(--bg-subtle)" stroke-width="3.5" />
            <circle cx="18" cy="18" r="16" fill="none" stroke="var(--accent)" stroke-width="3.5"
              stroke-dasharray="${ringDash}" stroke-dashoffset="${ringOffset}" stroke-linecap="round"
              transform="rotate(-90 18 18)" />
          </svg>
          <span>${today.xp || 0} / ${goalXp} XP</span>
        </div>
      </div>
    </div>

    <!-- 1. TEXTBOOK CONTINUE HERO (TOP OF HOME SCREEN) -->
    <div class="daily-hero tb-hero ${tbAllDone ? "done" : ""}">
      <div class="daily-hero-top">
        <span class="daily-status-chip">${tbHeroBadge}</span>
        <span class="daily-counter-chip">${gp.units_done} / ${gp.units_total} глав</span>
      </div>

      <h2 class="daily-hero-title">${tbHeroTitle}</h2>
      <p class="daily-hero-desc">${tbHeroDesc}</p>

      <div class="daily-bar-wrap">
        <div class="daily-bar-track">
          <div class="daily-bar-fill" style="width:${Math.max(gp.overall_pct ? 4 : 0, gp.overall_pct)}%;"></div>
        </div>
        <span class="daily-bar-pct">${gp.overall_pct}%</span>
      </div>

      <div class="daily-hero-actions">
        <button class="btn daily-cta-btn lg" id="continue-textbook-btn" data-next-unit="${escapeHtml(resumeUnit?.id || "")}" data-next-step="${escapeHtml(resumeUnit?.step || "theory")}">${tbHeroCta}</button>
        <button class="btn daily-ghost-btn sm" data-action="courses-toc">📚 Все ${gp.units_total} глав</button>
      </div>
    </div>

    <!-- 2. COMPACT 1-LINE DAILY TASKS STRIP -->
    <div class="daily-compact-bar ${dailyStripState}">
      <div class="daily-compact-info">
        <span class="daily-compact-text">${dailyStripText}</span>
        <div class="daily-compact-meter" title="${gp.daily_done} / ${gp.daily_target} заданий (${gp.daily_pct}%)">
          <div class="daily-compact-meter-fill" style="width:${Math.max(gp.daily_done ? 6 : 0, gp.daily_pct)}%;"></div>
        </div>
      </div>
      <div class="daily-compact-actions">
        <button class="chip-btn daily-compact-primary" id="start-daily-quest-btn">${dailyQuickLabel}</button>
        ${
          (stats.studied_total || 0) > 0
            ? `<button class="chip-btn" id="launch-srs-warmup-btn">🧠 Повторить${stats.srs_warmup_due > 0 ? ` (${stats.srs_warmup_due})` : ""}</button>`
            : ""
        }
        ${gp.practiced_today ? `<a class="chip-btn" id="home-sync-widget-btn" href="#">📲 Виджет</a>` : ""}
      </div>
    </div>

    <!-- 2. FULL TEXTBOOK GOAL & MEASURABLE COUNTDOWN -->
    <div class="card goal-card" style="margin-bottom: 24px;">
      <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; flex-wrap:wrap; margin-bottom:12px;">
        <div>
          <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
            <span class="pill indigo">📖 Цель: весь учебник</span>
            <span class="pill purple">🎓 ${escapeHtml(gp.current_level || "A1")} → ${escapeHtml(gp.target_level || "C1+")}</span>
            <span class="pill green">${gp.overall_pct}% выполнено</span>
            ${
              gp.days_to_deadline !== null
                ? `<span class="pill orange">📅 До дедлайна: ${gp.days_to_deadline} дн.${gp.est_daily_minutes_needed ? ` (~${gp.est_daily_minutes_needed} мин/день)` : ""}</span>`
                : ""
            }
          </div>
          <h2 style="margin:8px 0 3px; font-size:20px; letter-spacing:-0.02em;">${escapeHtml(gp.title)}</h2>
          <div style="font-size:13px; color:var(--text-secondary);">
            ${
              gp.units_left > 0
                ? `Осталось <strong>${gp.units_left}</strong> из ${gp.units_total} юнитов (~${gp.hours_left} ч) до цели уровня <strong>${escapeHtml(gp.target_level || "C1+")}</strong>`
                : `🎉 Все ${gp.units_total} глав учебника пройдены! Можно закреплять словарь, идиомы и эссе.`
            }
          </div>
        </div>
        <button type="button" class="btn secondary sm" id="toggle-goal-editor-btn" aria-expanded="false">✏️ Настроить цель</button>
      </div>

      <!-- Inline Goal Editor (drops open right below header!) -->
      <form id="goal-editor-form" class="goal-editor-box" hidden>
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
          <strong style="font-size:14.5px;">Настрой цель по учебнику и норму на день</strong>
          <div style="display:flex; gap:6px; flex-wrap:wrap;">
            ${GOAL_PRESETS.map((p) => `<button type="button" class="chip-btn" data-goal-preset="${p.id}">${p.label}</button>`).join("")}
          </div>
        </div>
        <div class="form-row-3" style="margin-bottom:10px;">
          <label class="field">
            <span>Название цели</span>
            <input type="text" id="g-title" value="${escapeHtml(gp.title)}" placeholder="Пройти весь учебник (A1 → C2)" />
          </label>
          <label class="field">
            <span>Целевой уровень</span>
            <select id="g-level">
              ${["B1", "B2", "C1", "C1+", "C2"].map((lvl) => `<option value="${lvl}" ${(gp.target_level || "C2") === lvl ? "selected" : ""}>${lvl}</option>`).join("")}
            </select>
          </label>
          <label class="field">
            <span>Дедлайн (опционально)</span>
            <input type="date" id="g-deadline" value="${escapeHtml(gp.deadline || "")}" />
          </label>
        </div>
        <div class="grid-5-compact" style="margin-bottom:12px;">
          <label class="field">
            <span>Заданий в день</span>
            <input type="number" id="g-daily" min="5" max="100" value="${gp.daily_target}" />
          </label>
          <label class="field">
            <span>Цель: часов</span>
            <input type="number" id="g-hours" min="5" max="2000" value="${gp.hours_target}" />
          </label>
          <label class="field">
            <span>Цель: слов (SRS)</span>
            <input type="number" id="g-words" min="20" max="10000" value="${gp.words_target}" />
          </label>
          <label class="field">
            <span>Цель: юнитов</span>
            <input type="number" id="g-topics" min="1" max="200" value="${gp.topics_target}" />
          </label>
          <label class="field">
            <span>Цель: заданий</span>
            <input type="number" id="g-drills" min="50" max="20000" value="${gp.drills_target}" />
          </label>
        </div>
        <div style="display:flex; gap:8px; justify-content:flex-end;">
          <button type="button" class="btn ghost sm" id="cancel-goal-editor">Отмена</button>
          <button type="submit" class="btn primary sm" id="save-goal-editor-btn">Сохранить цель</button>
        </div>
      </form>

      <div class="progress-track" style="height:9px; margin-bottom:12px;">
        <div class="progress-fill ${gp.overall_pct >= 100 ? "green" : ""}" style="width:${Math.max(2, gp.overall_pct)}%;"></div>
      </div>

      ${
        (gp.parts_progress || []).length
          ? `<div class="goal-parts-strip" style="margin-bottom:14px;">
              ${gp.parts_progress
                .map((p) => {
                  const isDone = p.done >= p.total && p.total > 0;
                  return `
                    <button type="button" class="goal-part-chip ${isDone ? "done" : ""}" data-open-part="${escapeHtml(p.code)}" title="Открыть Часть ${escapeHtml(p.code)} учебника">
                      <span class="goal-part-name">${isDone ? "✓ " : ""}Часть ${escapeHtml(p.code)} · ${escapeHtml(p.label)}</span>
                      <span class="goal-part-count">${p.done}/${p.total}</span>
                    </button>`;
                })
                .join("")}
            </div>`
          : ""
      }

      <div class="goal-metrics-grid-6">
        <div class="goal-metric-tile">
          <div class="goal-metric-label">📖 Юниты и темы</div>
          <div class="goal-metric-left">${gp.units_left > 0 ? `Осталось ${gp.units_left}` : "Все пройдены!"}</div>
          <div class="goal-metric-sub">${gp.units_done} из ${gp.units_total} глав (${gp.units_pct}%)</div>
          <div class="progress-track" style="margin-top:6px;"><div class="progress-fill" style="width:${gp.units_pct}%;"></div></div>
        </div>

        <div class="goal-metric-tile">
          <div class="goal-metric-label">⏱ Часы изучения</div>
          <div class="goal-metric-left">Осталось ${gp.hours_left} ч</div>
          <div class="goal-metric-sub">${gp.hours_done} из ${gp.hours_target} ч (${gp.hours_pct}%)</div>
          <div class="progress-track" style="margin-top:6px;"><div class="progress-fill" style="width:${gp.hours_pct}%;"></div></div>
        </div>

        <div class="goal-metric-tile">
          <div class="goal-metric-label">🎓 Путь по уровням</div>
          <div class="goal-metric-left">${escapeHtml(gp.current_level || "A1")} → ${escapeHtml(gp.target_level || "C1+")}</div>
          <div class="goal-metric-sub">${partsLeft > 0 ? `Осталось ${partsLeft} ${partsLeft === 1 ? "часть" : "части"} учебника` : "Целевой уровень достигнут!"}</div>
          <div class="progress-track" style="margin-top:6px;"><div class="progress-fill green" style="width:${levelPct}%;"></div></div>
        </div>

        <div class="goal-metric-tile">
          <div class="goal-metric-label">📚 Слова и термины</div>
          <div class="goal-metric-left">Осталось ${gp.words_left}</div>
          <div class="goal-metric-sub">Изучено ${gp.words_done} из ${gp.words_target} (${gp.words_pct}%)</div>
          <div class="progress-track" style="margin-top:6px;"><div class="progress-fill green" style="width:${gp.words_pct}%;"></div></div>
        </div>

        <div class="goal-metric-tile">
          <div class="goal-metric-label">🧩 Коллокации и обороты</div>
          <div class="goal-metric-left">Осталось ${gp.collocations_left ?? 0}</div>
          <div class="goal-metric-sub">Изучено ${gp.collocations_done ?? 0} из ${gp.collocations_total ?? 0} (${gp.collocations_pct ?? 0}%)</div>
          <div class="progress-track" style="margin-top:6px;"><div class="progress-fill" style="width:${gp.collocations_pct ?? 0}%;"></div></div>
        </div>

        <div class="goal-metric-tile">
          <div class="goal-metric-label">✨ Идиомы и фразовые</div>
          <div class="goal-metric-left">Осталось ${gp.idioms_left ?? 0}</div>
          <div class="goal-metric-sub">Изучено ${gp.idioms_done ?? 0} из ${gp.idioms_total ?? 0} (${gp.idioms_pct ?? 0}%)</div>
          <div class="progress-track" style="margin-top:6px;"><div class="progress-fill green" style="width:${gp.idioms_pct ?? 0}%;"></div></div>
        </div>
      </div>
    </div>

    <!-- 3. Свободная дополнительная тренировка -->
    <div class="section-title">
      <span>Дополнительная практика — выбери что хочешь</span>
      <span class="pill blue">Свободный режим</span>
    </div>
    <div class="grid-4" style="margin-bottom: 24px;">
      <div class="card interactive plan-card" data-action="srs">
        <div class="plan-card-top">
          <div class="plan-icon" style="background: var(--accent-soft); color: var(--accent);">${ICONS.cards}</div>
          <span class="pill blue">${stats.vocab_due} к повтору</span>
        </div>
        <div class="plan-title">Повторить слова (SRS)</div>
        <div class="plan-meta">Всего в словаре: ${stats.vocab_total} • Освоено: ${stats.vocab_mastered}</div>
      </div>

      <div class="card interactive plan-card" data-action="mixed-drill">
        <div class="plan-card-top">
          <div class="plan-icon" style="background: var(--indigo-soft); color: var(--indigo);">${ICONS.keyboard}</div>
          <span class="pill indigo">Микс фраз</span>
        </div>
        <div class="plan-title">Тренажёр перевода</div>
        <div class="plan-meta">Письмо, диктант, сборка и голосовой ввод</div>
      </div>

      <div class="card interactive plan-card" data-action="chat">
        <div class="plan-card-top">
          <div class="plan-icon" style="background: var(--purple-soft); color: var(--purple);">${ICONS.mic}</div>
          <span class="pill purple">Speaking</span>
        </div>
        <div class="plan-title">Разговор с AI</div>
        <div class="plan-meta">Ролевые сценарии, JKU Office Hours и фидбек</div>
      </div>

      <div class="card interactive plan-card" data-action="weak-spots">
        <div class="plan-card-top">
          <div class="plan-icon" style="background: ${stats.active_errors > 0 ? "var(--red-soft)" : "var(--green-soft)"}; color: ${stats.active_errors > 0 ? "var(--red)" : "var(--green)"};">${ICONS.alert}</div>
          <span class="pill ${stats.active_errors > 0 ? "red" : "green"}">${stats.active_errors} активных</span>
        </div>
        <div class="plan-title">Работа над ошибками</div>
        <div class="plan-meta">Точность ответов: ${stats.accuracy}% • Правило 3 дней</div>
      </div>
    </div>

    <div class="grid-dashboard">
      <div style="display:flex; flex-direction:column; gap:18px;">
        ${
          jkuTopics.length
            ? `
        <div class="card" style="background: linear-gradient(135deg, var(--accent-soft), var(--purple-soft)); border-color: var(--border-strong);">
          <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:14px; flex-wrap:wrap;">
            <div>
              <div class="pill indigo" style="margin-bottom:8px;">🎓 JKU Linz • Artificial Intelligence Track</div>
              <h2 style="margin:0 0 6px; font-size:20px; letter-spacing:-0.02em;">Университетский английский для AI</h2>
              <p style="margin:0; color:var(--text-secondary); font-size:14px;">
                AI & ML, Linear Algebra & Calculus, Probability & Statistics, Algorithms & DS, Academic Papers — плюс загрузка ваших конспектов.
              </p>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
              <button class="btn primary sm" data-action="jku-drill">Начать JKU микс</button>
              <button class="btn secondary sm" data-action="writing">✍️ Эссе и Thesis B2–C1</button>
              <button class="btn secondary sm" data-action="studio">Загрузить конспект</button>
            </div>
          </div>
          <div class="grid-2" style="margin-top:14px; gap:10px;">
            ${jkuTopics
              .map(
                (t) => `
              <div class="card interactive" style="padding:13px 15px; border-radius:15px;" data-open-topic="${escapeHtml(t.id)}">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                  <span style="font-weight:700; font-size:13.5px;">${escapeHtml(t.title)}</span>
                  <span class="pill blue">${t.progress_pct}%</span>
                </div>
                <div class="progress-track" style="margin-top:8px;">
                  <div class="progress-fill ${t.progress_pct === 100 ? "green" : ""}" style="width:${t.progress_pct}%;"></div>
                </div>
              </div>`
              )
              .join("")}
          </div>
        </div>`
            : ""
        }

        <div class="card">
          <div class="section-title">
            <span>Карта курса и грамматики</span>
            <button class="btn ghost sm" data-action="courses">Все темы →</button>
          </div>
          <div style="display:flex; flex-direction:column; gap:10px;">
            ${[...grammarTopics, ...cefrTopics]
              .slice(0, 6)
              .map(
                (t) => `
              <div class="card interactive" style="padding:14px 16px; border-radius:15px; box-shadow:none;" data-open-topic="${escapeHtml(t.id)}">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:10px;">
                  <div>
                    <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
                      <span class="pill ${t.level === "C1" ? "purple" : t.level === "B2" ? "indigo" : "blue"}">${escapeHtml(t.level)}</span>
                      <strong style="font-size:14.5px;">${escapeHtml(t.title)}</strong>
                    </div>
                    <div style="font-size:12.5px; color:var(--text-secondary); margin-top:3px;">${escapeHtml(t.subtitle)}</div>
                  </div>
                  <span style="font-weight:700; font-size:13px; color:var(--text-secondary); font-variant-numeric:tabular-nums;">${t.completed_count}/${t.exercise_count}</span>
                </div>
                <div class="progress-track" style="margin-top:10px;">
                  <div class="progress-fill ${t.progress_pct === 100 ? "green" : ""}" style="width:${t.progress_pct}%;"></div>
                </div>
              </div>`
              )
              .join("")}
          </div>
        </div>
      </div>

      <div style="display:flex; flex-direction:column; gap:18px;">
        <div class="card">
          <div class="section-title">
            <span>Активность за 7 дней</span>
            <span class="pill green">XP</span>
          </div>
          <div class="bar-chart">
            ${weekly
              .map((w) => {
                const h = Math.max(6, Math.round((w.xp / maxWeeklyXp) * 100));
                return `
                  <div class="bar-col">
                    <span class="bar-val">${w.xp || ""}</span>
                    <div class="bar-stick-wrap">
                      <div class="bar-stick" style="height:${w.xp ? h : 4}%; opacity:${w.xp ? 1 : 0.25};"></div>
                    </div>
                    <span class="bar-label">${w.label}</span>
                  </div>`;
              })
              .join("")}
          </div>
        </div>

        <div class="card">
          <div class="section-title"><span>Быстрая статистика</span></div>
          <div style="display:flex; flex-direction:column; gap:11px; font-size:14px;">
            <div style="display:flex; justify-content:space-between;">
              <span style="color:var(--text-secondary);">Точность в тренажёре</span>
              <strong>${stats.accuracy}%</strong>
            </div>
            <div style="display:flex; justify-content:space-between;">
              <span style="color:var(--text-secondary);">Выучено слов (SRS)</span>
              <strong>${stats.vocab_mastered} / ${stats.vocab_total}</strong>
            </div>
            <div style="display:flex; justify-content:space-between;">
              <span style="color:var(--text-secondary);">Закрыто ошибок</span>
              <strong style="color:var(--green);">${stats.resolved_errors}</strong>
            </div>
            <div style="display:flex; justify-content:space-between;">
              <span style="color:var(--text-secondary);">Режим AI</span>
              <strong>${settings.has_gemini_key && settings.ai_provider === "gemini" ? "Gemini Live" : settings.ai_provider === "ollama" ? "Ollama Local" : "Smart Offline"}</strong>
            </div>
          </div>
          <button class="btn secondary sm" style="width:100%; margin-top:14px;" data-action="settings">
            Открыть настройки
          </button>
        </div>
      </div>
    </div>
  `;

  // Daily Quest launch
  root.querySelector("#start-daily-quest-btn")?.addEventListener("click", () => {
    if (gp.daily_completed) {
      navigate("daily", { count: 10, isBonus: true });
    } else {
      navigate("daily", { count: gp.daily_remaining || gp.daily_target });
    }
  });

  root.querySelector("#launch-srs-warmup-btn")?.addEventListener("click", () => {
    openSrsWarmupModal({
      lang: language,
      settings,
      includeRecent: true,
      limit: 7,
      onComplete: () => refresh(),
      toast,
    });
  });

  const homeWidgetBtn = root.querySelector("#home-sync-widget-btn");
  if (homeWidgetBtn) {
    api.getWidgetPayload(language)
      .then((wp) => {
        homeWidgetBtn.href = buildScriptableSyncUrl(wp);
      })
      .catch(() => {});
  }

  root.querySelector("#open-widget-guide-btn")?.addEventListener("click", () => {
    navigate("settings", { focusSection: "widget" });
  });

  // Goal Editor toggle & submit
  const editorForm = root.querySelector("#goal-editor-form");
  const toggleGoalBtn = root.querySelector("#toggle-goal-editor-btn");
  const setGoalEditorOpen = (open) => {
    if (!editorForm) return;
    editorForm.hidden = !open;
    if (toggleGoalBtn) {
      toggleGoalBtn.textContent = open ? "✕ Закрыть" : "✏️ Настроить цель";
      toggleGoalBtn.setAttribute("aria-expanded", open ? "true" : "false");
    }
    if (open) {
      editorForm.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }
  };
  toggleGoalBtn?.addEventListener("click", () => {
    setGoalEditorOpen(editorForm?.hidden);
  });
  root.querySelector("#cancel-goal-editor")?.addEventListener("click", () => {
    setGoalEditorOpen(false);
  });
  root.querySelectorAll("[data-goal-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = GOAL_PRESETS.find((x) => x.id === btn.getAttribute("data-goal-preset"));
      if (!p) return;
      root.querySelector("#g-title").value = p.title;
      if (root.querySelector("#g-level")) root.querySelector("#g-level").value = p.goal_target_level || "C1+";
      root.querySelector("#g-daily").value = p.daily_quest_target;
      root.querySelector("#g-hours").value = p.goal_target_hours;
      root.querySelector("#g-words").value = p.id === "full_textbook" && stats.vocab_total ? String(stats.vocab_total) : p.goal_target_words;
      root.querySelector("#g-topics").value = p.goal_target_topics;
      root.querySelector("#g-drills").value = p.goal_target_drills;
    });
  });

  root.querySelector("#continue-textbook-btn")?.addEventListener("click", (e) => {
    const unitId = e.currentTarget.getAttribute("data-next-unit");
    const step = e.currentTarget.getAttribute("data-next-step") || "theory";
    if (unitId) navigate("courses", { topicId: unitId, step });
    else navigate("courses");
  });
  root.querySelector('[data-action="courses-toc"]')?.addEventListener("click", () => navigate("courses", { showToc: true }));

  root.querySelectorAll("[data-open-part]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const code = btn.getAttribute("data-open-part");
      const inRange = (u) => {
        if (code === "I") return u >= 1 && u <= 7;
        if (code === "II") return u >= 8 && u <= 13;
        if (code === "III") return u >= 14 && u <= 17;
        if (code === "IV") return u >= 18 && u <= 22;
        if (code === "V") return u >= 23 && u <= 26;
        return u >= 27;
      };
      const partUnits = topics
        .filter((t) => t.unit_number && inRange(t.unit_number))
        .sort((a, b) => a.unit_number - b.unit_number);
      const target = partUnits.find((t) => (t.progress_pct || 0) < 80) || partUnits[0];
      if (target) navigate("courses", { topicId: target.id, step: "theory" });
      else navigate("courses");
    });
  });

  editorForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const saveBtn = root.querySelector("#save-goal-editor-btn");
    if (saveBtn) {
      saveBtn.disabled = true;
      saveBtn.textContent = "Сохраняем...";
    }
    try {
      await api.saveSettings({
        goal_title: root.querySelector("#g-title").value.trim() || "Пройти весь учебник (A1 → C2 & JKU AI)",
        goal_target_level: root.querySelector("#g-level")?.value || "C2",
        goal_deadline: root.querySelector("#g-deadline").value || "",
        daily_quest_target: String(Math.max(5, Number(root.querySelector("#g-daily").value || 30))),
        goal_target_hours: String(Math.max(1, Number(root.querySelector("#g-hours").value || 80))),
        goal_target_words: String(Math.max(10, Number(root.querySelector("#g-words").value || 642))),
        goal_target_topics: String(Math.max(1, Number(root.querySelector("#g-topics").value || 30))),
        goal_target_drills: String(Math.max(20, Number(root.querySelector("#g-drills").value || 1200))),
      });
      syncWidgetToGist(language, { force: true }).catch(() => {});
      setGoalEditorOpen(false);
      toast("✅ Цель по учебнику обновлена!");
      await refresh();
    } catch (err) {
      toast(`Ошибка сохранения цели: ${err.message}`);
      if (saveBtn) {
        saveBtn.disabled = false;
        saveBtn.textContent = "Сохранить цель";
      }
    }
  });

  root.querySelector('[data-action="srs"]')?.addEventListener("click", () => navigate("vocabulary", { startReview: true }));
  root.querySelector('[data-action="mixed-drill"]')?.addEventListener("click", () => navigate("practice", { mode: "mixed" }));
  root.querySelector('[data-action="jku-drill"]')?.addEventListener("click", () => navigate("practice", { mode: "jku" }));
  root.querySelector('[data-action="chat"]')?.addEventListener("click", () => navigate("chat"));
  root.querySelector('[data-action="weak-spots"]')?.addEventListener("click", () => {
    if (stats.active_errors > 0) navigate("practice", { mode: "weak_spots" });
    else navigate("errors");
  });
  root.querySelectorAll('[data-action="courses"]').forEach((el) => {
    el.addEventListener("click", () => navigate("courses"));
  });
  root.querySelector('[data-action="writing"]')?.addEventListener("click", () => navigate("writing"));
  root.querySelector('[data-action="studio"]')?.addEventListener("click", () => navigate("studio"));
  root.querySelector('[data-action="settings"]')?.addEventListener("click", () => navigate("settings"));

  root.querySelectorAll("[data-open-topic]").forEach((el) => {
    el.addEventListener("click", () => navigate("courses", { topicId: el.getAttribute("data-open-topic") }));
  });
}
