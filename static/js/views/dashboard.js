import { ICONS } from "../icons.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

export function renderDashboard(root, ctx) {
  const { data, navigate } = ctx;
  const { streak, today, weekly, stats, topics, settings, language } = data;
  const goalXp = Number(settings.daily_goal_xp || 60);
  const xpPct = Math.min(100, Math.round(((today.xp || 0) / goalXp) * 100));
  const ringDash = 100.5;
  const ringOffset = ringDash - (ringDash * xpPct) / 100;

  const jkuTopics = topics.filter((t) => t.track === "jku_ai");
  const grammarTopics = topics.filter((t) => t.track === "grammar");
  const cefrTopics = topics.filter((t) => t.track === "cefr");

  const maxWeeklyXp = Math.max(20, ...weekly.map((w) => w.xp));
  const langLabel = language === "de" ? "Deutsch (DE)" : "English (EN)";

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Привет! Готов к практике?</h1>
        <p class="page-subtitle">Активный язык: <strong>${langLabel}</strong> • ${today.drills_completed} фраз и ${today.words_reviewed} слов сегодня</p>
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

    <!-- План на сегодня -->
    <div class="section-title">
      <span>План на сегодня</span>
      <span class="pill blue">${xpPct}% цели выполнено</span>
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

        <!-- Карта курса и продвинутой грамматики -->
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

      <!-- Правая колонка: Активность и быстрая сводка -->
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
            Настроить Gemini API и iPhone PWA
          </button>
        </div>
      </div>
    </div>
  `;

  root.querySelector('[data-action="srs"]')?.addEventListener("click", () => navigate("vocabulary", { startReview: true }));
  root.querySelector('[data-action="mixed-drill"]')?.addEventListener("click", () => navigate("practice", { mode: "mixed" }));
  root.querySelector('[data-action="jku-drill"]')?.addEventListener("click", () => navigate("practice", { mode: "jku" }));
  root.querySelector('[data-action="chat"]')?.addEventListener("click", () => navigate("chat"));
  root.querySelector('[data-action="weak-spots"]')?.addEventListener("click", () => {
    if (stats.active_errors > 0) navigate("practice", { mode: "weak_spots" });
    else navigate("errors");
  });
  root.querySelector('[data-action="courses"]')?.addEventListener("click", () => navigate("courses"));
  root.querySelector('[data-action="writing"]')?.addEventListener("click", () => navigate("writing"));
  root.querySelector('[data-action="studio"]')?.addEventListener("click", () => navigate("studio"));
  root.querySelector('[data-action="settings"]')?.addEventListener("click", () => navigate("settings"));

  root.querySelectorAll("[data-open-topic]").forEach((el) => {
    el.addEventListener("click", () => navigate("courses", { topicId: el.getAttribute("data-open-topic") }));
  });
}
