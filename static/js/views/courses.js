import { api } from "../api.js";
import { ICONS } from "../icons.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function renderSimpleMarkdown(md = "") {
  const lines = md.split("\n");
  let html = "";
  let inList = false;
  for (const raw of lines) {
    const line = raw.trim();
    if (!line) {
      if (inList) { html += "</ul>"; inList = false; }
      continue;
    }
    const fmt = (txt) =>
      escapeHtml(txt)
        .replace(/`([^`]+)`/g, "<code>$1</code>")
        .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
        .replace(/\*([^*]+)\*/g, "<em>$1</em>");

    if (line.startsWith("### ")) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<h3>${fmt(line.slice(4))}</h3>`;
    } else if (/^[-*]\s+/.test(line) || /^\d+\.\s+/.test(line)) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += `<li>${fmt(line.replace(/^([-*]|\d+\.)\s+/, ""))}</li>`;
    } else {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<p>${fmt(line)}</p>`;
    }
  }
  if (inList) html += "</ul>";
  return html;
}

export async function renderCourses(root, ctx) {
  const { data, navigate, params = {}, toast, refresh } = ctx;
  let activeTrack = params.track || "all";
  let selectedTopicId = params.topicId || null;

  async function draw() {
    if (selectedTopicId) {
      root.innerHTML = `<div class="loading-state"><div class="spinner"></div></div>`;
      const topic = await api.getTopicDetail(selectedTopicId);
      root.innerHTML = `
        <div class="page-header">
          <div>
            <button class="btn ghost sm" id="back-to-courses" style="margin-bottom:8px; padding-left:0;">← Все темы</button>
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:6px;">
              <span class="pill indigo">${escapeHtml(topic.level)}</span>
              <span class="pill blue">${escapeHtml(topic.category)}</span>
              ${topic.is_custom ? `<span class="pill purple">Мой материал</span>` : ""}
            </div>
            <h1 class="page-title">${escapeHtml(topic.title)}</h1>
            <p class="page-subtitle">${escapeHtml(topic.subtitle)}</p>
          </div>
          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            ${topic.is_custom ? `<button class="btn danger sm" id="delete-topic-btn">${ICONS.trash} Удалить</button>` : ""}
            <button class="btn primary lg" id="start-topic-drill">Начать практику (${topic.exercises.length}) ${ICONS.arrowRight}</button>
          </div>
        </div>

        <div class="grid-dashboard">
          <div class="card theory-box">
            <div class="section-title"><span>Теория и тонкости</span></div>
            ${renderSimpleMarkdown(topic.theory_md || "Практикуйте фразы ниже для закрепления темы.")}

            ${
              topic.key_patterns?.length
                ? `
              <h3 style="margin-top:18px;">Ключевые конструкции</h3>
              <div style="display:flex; flex-wrap:wrap; gap:8px;">
                ${topic.key_patterns.map((p) => `<span class="pill blue" style="font-size:13px; padding:6px 12px;">${escapeHtml(p)}</span>`).join("")}
              </div>`
                : ""
            }
          </div>

          <div class="card">
            <div class="section-title"><span>Фразы в уроке (${topic.exercises.length})</span></div>
            <div style="display:flex; flex-direction:column; gap:10px; max-height:460px; overflow-y:auto;">
              ${topic.exercises
                .map(
                  (ex, i) => `
                <div style="padding:11px 13px; border-radius:13px; background:var(--bg-canvas); border:1px solid var(--border-hairline);">
                  <div style="display:flex; justify-content:space-between; gap:8px;">
                    <span style="font-size:13.5px; font-weight:600;">${i + 1}. ${escapeHtml(ex.prompt_ru)}</span>
                    ${ex.correct_count > 0 ? `<span class="pill green">✓</span>` : ""}
                  </div>
                  <div style="font-size:12.5px; color:var(--text-secondary); margin-top:4px;">${escapeHtml(ex.hint || ex.error_category)}</div>
                </div>`
                )
                .join("")}
            </div>
          </div>
        </div>
      `;

      root.querySelector("#back-to-courses").addEventListener("click", () => {
        selectedTopicId = null;
        draw();
      });
      root.querySelector("#start-topic-drill").addEventListener("click", () => {
        navigate("practice", { mode: "topic", topicId: topic.id });
      });
      root.querySelector("#delete-topic-btn")?.addEventListener("click", async () => {
        await api.deleteTopic(topic.id);
        toast("Пользовательская тема удалена");
        selectedTopicId = null;
        await navigate("courses");
      });
      return;
    }

    const topics = data.topics;
    const filtered = activeTrack === "all" ? topics : topics.filter((t) => t.track === activeTrack);

    root.innerHTML = `
      <div class="page-header">
        <div>
          <h1 class="page-title">Курсы, грамматика и JKU AI</h1>
          <p class="page-subtitle">Системные уроки A0–C1, продвинутые конструкции (Conditionals, Inversion, Связки, Идиомы) и университетские модули</p>
        </div>
        <button class="btn primary" id="open-studio-btn">${ICONS.plus} Загрузить свою тему</button>
      </div>

      <div style="margin-bottom:20px;">
        <div class="segmented" id="track-filter">
          <button class="seg-btn ${activeTrack === "all" ? "active" : ""}" data-track="all">Все (${topics.length})</button>
          <button class="seg-btn ${activeTrack === "jku_ai" ? "active" : ""}" data-track="jku_ai">🎓 JKU AI</button>
          <button class="seg-btn ${activeTrack === "grammar" ? "active" : ""}" data-track="grammar">⚡ Грамматика B2–C1</button>
          <button class="seg-btn ${activeTrack === "cefr" ? "active" : ""}" data-track="cefr">📘 База A0–B1</button>
          <button class="seg-btn ${activeTrack === "custom" ? "active" : ""}" data-track="custom">✨ Мои загрузки</button>
        </div>
      </div>

      ${
        filtered.length
          ? `<div class="grid-3">
              ${filtered
                .map(
                  (t) => `
                <div class="card interactive" style="display:flex; flex-direction:column; gap:10px;" data-topic-card="${escapeHtml(t.id)}">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                    <span class="pill ${t.track === "jku_ai" ? "indigo" : t.level === "C1" ? "purple" : "blue"}">${escapeHtml(t.category)}</span>
                    <span class="pill">${escapeHtml(t.level)}</span>
                  </div>
                  <div style="font-size:16px; font-weight:700; letter-spacing:-0.015em;">${escapeHtml(t.title)}</div>
                  <div style="font-size:13.5px; color:var(--text-secondary); flex:1;">${escapeHtml(t.subtitle)}</div>
                  <div style="margin-top:6px;">
                    <div style="display:flex; justify-content:space-between; font-size:12px; color:var(--text-secondary); margin-bottom:5px;">
                      <span>${t.completed_count} из ${t.exercise_count} фраз</span>
                      <strong>${t.progress_pct}%</strong>
                    </div>
                    <div class="progress-track">
                      <div class="progress-fill ${t.progress_pct === 100 ? "green" : ""}" style="width:${t.progress_pct}%;"></div>
                    </div>
                  </div>
                </div>`
                )
                .join("")}
            </div>`
          : `<div class="card empty-card">
              <p>В этом разделе пока нет тем.</p>
              <button class="btn primary sm" id="empty-upload-btn">Загрузить конспект или создать тему</button>
            </div>`
      }
    `;

    root.querySelector("#open-studio-btn")?.addEventListener("click", () => navigate("studio"));
    root.querySelector("#empty-upload-btn")?.addEventListener("click", () => navigate("studio"));
    root.querySelectorAll("#track-filter .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeTrack = btn.getAttribute("data-track");
        draw();
      });
    });
    root.querySelectorAll("[data-topic-card]").forEach((card) => {
      card.addEventListener("click", () => {
        selectedTopicId = card.getAttribute("data-topic-card");
        draw();
      });
    });
  }

  await draw();
}
