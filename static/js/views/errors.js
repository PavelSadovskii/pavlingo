import { api } from "../api.js";
import { ICONS } from "../icons.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

export async function renderErrors(root, ctx) {
  const { data, navigate, toast, refresh } = ctx;
  const lang = data.language;
  let statusFilter = "active";

  async function draw() {
    const res = await api.getErrors(lang, statusFilter);
    const items = res.items || [];
    const breakdown = res.breakdown || [];
    const totalMistakes = breakdown.reduce((acc, b) => acc + b.count, 0) || 1;
    const colors = ["var(--red)", "var(--orange)", "var(--accent)", "var(--purple)", "var(--green)"];

    root.innerHTML = `
      <div class="page-header">
        <div>
          <h1 class="page-title">Журнал ошибок и слабые места</h1>
          <p class="page-subtitle">Ошибки из тренажёра и AI-чата собираются автоматически и закрываются после 3 безошибочных повторений в разные дни</p>
        </div>
        ${
          data.stats.active_errors > 0
            ? `<button class="btn primary lg" id="drill-weak-btn">🎯 Отработать ${data.stats.active_errors} ошибок</button>`
            : `<button class="btn secondary" id="go-practice-btn">Перейти к тренажёру</button>`
        }
      </div>

      <div class="grid-4" style="margin-bottom:20px;">
        <div class="card">
          <div style="font-size:13px; color:var(--text-secondary);">Точность ответов</div>
          <div style="font-size:28px; font-weight:700; margin-top:4px;">${data.stats.accuracy}%</div>
        </div>
        <div class="card">
          <div style="font-size:13px; color:var(--text-secondary);">Активных ошибок</div>
          <div style="font-size:28px; font-weight:700; margin-top:4px; color:var(--red);">${data.stats.active_errors}</div>
        </div>
        <div class="card">
          <div style="font-size:13px; color:var(--text-secondary);">Успешно закрыто</div>
          <div style="font-size:28px; font-weight:700; margin-top:4px; color:var(--green);">${data.stats.resolved_errors}</div>
        </div>
        <div class="card">
          <div style="font-size:13px; color:var(--text-secondary);">Всего попыток</div>
          <div style="font-size:28px; font-weight:700; margin-top:4px;">${data.stats.total_attempts}</div>
        </div>
      </div>

      <div class="grid-dashboard">
        <div class="card">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:14px;">
            <strong style="font-size:17px;">Зафиксированные ошибки</strong>
            <div class="segmented" id="err-status-seg">
              <button class="seg-btn ${statusFilter === "active" ? "active" : ""}" data-s="active">Активные</button>
              <button class="seg-btn ${statusFilter === "resolved" ? "active" : ""}" data-s="resolved">Закрытые</button>
              <button class="seg-btn ${statusFilter === "all" ? "active" : ""}" data-s="all">Все</button>
            </div>
          </div>

          ${
            items.length
              ? `<div style="display:flex; flex-direction:column; gap:10px;">
                  ${items
                    .map(
                      (e) => `
                    <div style="padding:14px 16px; border-radius:16px; background:var(--bg-canvas); border:1px solid var(--border-hairline); display:flex; flex-direction:column; gap:7px;">
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                        <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap;">
                          <span class="pill ${e.status === "resolved" ? "green" : "red"}">${escapeHtml(e.category)}</span>
                          <span class="pill">Повторов ошибки: ${e.mistake_count}</span>
                          <span class="pill blue">Реабилитация: ${e.rehab_streak}/3</span>
                        </div>
                        <div style="display:flex; gap:6px;">
                          ${e.status === "active" ? `<button class="chip-btn" data-resolve="${e.id}">✓ Закрыть</button>` : ""}
                          <button class="icon-btn" style="width:28px; height:28px;" data-del-err="${e.id}">${ICONS.trash}</button>
                        </div>
                      </div>
                      ${e.prompt_ru ? `<div style="font-size:13px; color:var(--text-secondary);">${escapeHtml(e.prompt_ru)}</div>` : ""}
                      <div style="font-size:15px;">
                        <span class="diff-wrong">${escapeHtml(e.user_answer)}</span>
                        <span style="margin:0 6px; color:var(--text-tertiary);">→</span>
                        <span class="diff-expected">${escapeHtml(e.correct_answer)}</span>
                      </div>
                      ${e.explanation_ru ? `<div style="font-size:13px; color:var(--text-secondary);">💡 ${escapeHtml(e.explanation_ru)}</div>` : ""}
                    </div>`
                    )
                    .join("")}
                </div>`
              : `<div class="empty-card">
                  <div style="font-size:36px; margin-bottom:6px;">🌟</div>
                  <p>${statusFilter === "active" ? "Активных ошибок пока нет — отличная работа!" : "Список пуст."}</p>
                </div>`
          }
        </div>

        <div class="card">
          <div class="section-title"><span>Анализ слабых мест</span></div>
          ${
            breakdown.length
              ? `<div style="display:flex; flex-direction:column; gap:14px;">
                  ${breakdown
                    .map((b, i) => {
                      const pct = Math.round((b.count / totalMistakes) * 100);
                      return `
                        <div>
                          <div style="display:flex; justify-content:space-between; font-size:13.5px; margin-bottom:5px;">
                            <strong>${escapeHtml(b.category)}</strong>
                            <span style="color:var(--text-secondary);">${pct}% (${b.count})</span>
                          </div>
                          <div class="progress-track">
                            <div class="progress-fill" style="width:${pct}%; background:${colors[i % colors.length]};"></div>
                          </div>
                          ${
                            b.remediation?.topic_id
                              ? `<div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:7px;">
                                  <button class="chip-btn" data-err-theory="${escapeHtml(b.remediation.topic_id)}">📖 ${escapeHtml(b.remediation.unit_label)}</button>
                                  <button class="chip-btn" data-err-drill="${escapeHtml(b.remediation.topic_id)}" data-err-mode="${escapeHtml(b.remediation.practice_mode || "cloze")}" style="color:var(--accent); font-weight:700;">⚡ Закрепить</button>
                                </div>`
                              : ""
                          }
                        </div>`;
                    })
                    .join("")}
                </div>`
              : `<p style="color:var(--text-secondary); font-size:14px;">Когда появятся ошибки в тренажёре или AI-чате, здесь отобразится распределение по категориям (артикли, времена, предлоги, порядок слов).</p>`
          }
        </div>
      </div>
    `;

    root.querySelector("#drill-weak-btn")?.addEventListener("click", () => navigate("practice", { mode: "weak_spots" }));
    root.querySelector("#go-practice-btn")?.addEventListener("click", () => navigate("practice", { mode: "mixed" }));
    root.querySelectorAll("[data-err-theory]").forEach((btn) => {
      btn.addEventListener("click", () => navigate("courses", { topicId: btn.getAttribute("data-err-theory"), step: "theory" }));
    });
    root.querySelectorAll("[data-err-drill]").forEach((btn) => {
      btn.addEventListener("click", () =>
        navigate("practice", {
          mode: "topic",
          topicId: btn.getAttribute("data-err-drill"),
          practiceMode: btn.getAttribute("data-err-mode") || "cloze",
          limit: 15,
        })
      );
    });
    root.querySelectorAll("#err-status-seg .seg-btn").forEach((b) => {
      b.addEventListener("click", () => {
        statusFilter = b.getAttribute("data-s");
        draw();
      });
    });
    root.querySelectorAll("[data-resolve]").forEach((b) => {
      b.addEventListener("click", async () => {
        await api.rehabError(Number(b.getAttribute("data-resolve")), { resolve: true });
        toast("Ошибка отмечена как отработанная");
        await refresh({ silent: true });
        draw();
      });
    });
    root.querySelectorAll("[data-del-err]").forEach((b) => {
      b.addEventListener("click", async () => {
        await api.deleteError(Number(b.getAttribute("data-del-err")));
        toast("Запись удалена");
        await refresh({ silent: true });
        draw();
      });
    });
  }

  await draw();
}
