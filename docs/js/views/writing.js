import { api } from "../api.js";
import { ICONS } from "../icons.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function countWords(text) {
  const m = text.trim().match(/[A-Za-zÄÖÜäöüß0-9'-]+/g);
  return m ? m.length : 0;
}

function countParagraphs(text) {
  return text.trim().split(/\n\s*\n+/).filter((p) => p.trim()).length;
}

export async function renderWriting(root, ctx) {
  const { data, toast, refresh } = ctx;
  const lang = data.language;
  const hasGemini = Boolean(data.settings.has_gemini_key && data.settings.ai_provider === "gemini");

  root.innerHTML = `<div class="loading-state"><div class="spinner"></div><p>Загрузка студии академического письма...</p></div>`;
  let payload = await api.getWritingTasks(lang);

  let activeTab = "roadmap"; // 'roadmap' | 'history'
  let activeTask = null;
  let draftText = "";
  let customTopic = "";
  let showOutline = false;
  let activePhraseGroup = 0;
  let evaluation = null;
  let evaluating = false;

  async function reloadData() {
    payload = await api.getWritingTasks(lang);
  }

  function renderRubricBar(label, score) {
    const val = Number(score || 0);
    const color = val >= 85 ? "var(--green)" : val >= 70 ? "var(--accent)" : "var(--orange)";
    return `
      <div>
        <div style="display:flex; justify-content:space-between; font-size:13px; margin-bottom:4px;">
          <strong>${escapeHtml(label)}</strong>
          <span style="font-variant-numeric:tabular-nums; color:var(--text-secondary);">${val} / 100</span>
        </div>
        <div class="progress-track">
          <div class="progress-fill" style="width:${val}%; background:${color};"></div>
        </div>
      </div>`;
  }

  function renderEvaluationBlock(ev) {
    if (!ev) return "";
    const rub = ev.rubric || {};
    const m = ev.metrics || {};
    const corrs = ev.corrections || [];
    return `
      <div class="card" style="margin-top:20px; border-color:var(--border-strong);">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:16px;">
          <div>
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
              <h2 style="margin:0; font-size:21px; letter-spacing:-0.02em;">Академический разбор</h2>
              <span class="pill ${ev.overall_score >= 82 ? "green" : ev.overall_score >= 68 ? "blue" : "orange"}">Оценка: ${ev.overall_score} / 100</span>
              <span class="pill purple">Уровень текста: ${escapeHtml(ev.estimated_cefr || "B2")}</span>
            </div>
            <div style="font-size:12.5px; color:var(--text-secondary); margin-top:4px;">
              Слов: ${m.word_count || 0} • Предложений: ${m.sentence_count || 0} (ср. длина ${m.avg_sentence_len || 0}) • Абзацев: ${m.paragraph_count || 0} • Лекс. разнообразие: ${m.lexical_diversity || 0}%
            </div>
          </div>
          <span class="pill ${ev.ai_mode === "gemini" ? "green" : "blue"}">
            ${ev.ai_mode === "gemini" ? "✦ Gemini C1 Supervisor" : "⚡ Academic Analyzer"}
          </span>
        </div>

        <div class="grid-2" style="gap:14px; margin-bottom:18px;">
          ${renderRubricBar("Структура и объём", rub.structure)}
          ${renderRubricBar("Связность и переходы", rub.cohesion)}
          ${renderRubricBar("Академический стиль и лексика", rub.academic_style)}
          ${renderRubricBar("Грамматика и точность", rub.grammar)}
        </div>

        ${
          m.connectors_used?.length || m.hedging_used?.length
            ? `
          <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:16px; padding:12px 14px; border-radius:14px; background:var(--bg-canvas); border:1px solid var(--border-hairline); font-size:13px;">
            <div><strong>Найденные связки:</strong> ${
              m.connectors_used?.length
                ? m.connectors_used.map((c) => `<span class="pill blue" style="margin:2px;">${escapeHtml(c)}</span>`).join("")
                : `<span style="color:var(--text-tertiary);">пока не найдены</span>`
            }</div>
            ${
              lang === "en"
                ? `<div><strong>Hedging:</strong> ${
                    m.hedging_used?.length
                      ? m.hedging_used.map((h) => `<span class="pill green" style="margin:2px;">${escapeHtml(h)}</span>`).join("")
                      : `<span style="color:var(--text-tertiary);">не использован</span>`
                  }</div>`
                : ""
            }
          </div>`
            : ""
        }

        <div class="grid-2" style="gap:14px;">
          <div style="padding:14px 16px; border-radius:15px; background:var(--green-soft);">
            <strong style="color:var(--green); display:block; margin-bottom:6px;">Что получилось сильно</strong>
            <ul style="margin:0; padding-left:18px; font-size:13.5px; display:flex; flex-direction:column; gap:5px;">
              ${(ev.strengths_ru?.length ? ev.strengths_ru : ["Отличная база — продолжайте развивать аргументацию."])
                .map((s) => `<li>${escapeHtml(s)}</li>`)
                .join("")}
            </ul>
          </div>
          <div style="padding:14px 16px; border-radius:15px; background:var(--accent-soft);">
            <strong style="color:var(--accent); display:block; margin-bottom:6px;">Шаги к уровню C1 / Бакалаврской</strong>
            <ul style="margin:0; padding-left:18px; font-size:13.5px; display:flex; flex-direction:column; gap:5px;">
              ${(ev.improvements_ru?.length ? ev.improvements_ru : ["Попробуйте следующий этап с большим объёмом и контраргументами."])
                .map((s) => `<li>${escapeHtml(s)}</li>`)
                .join("")}
            </ul>
          </div>
        </div>

        ${
          corrs.length
            ? `
          <div style="margin-top:16px;">
            <strong style="display:block; margin-bottom:8px; font-size:15px;">Точечные правки стиля и грамматики (${corrs.length})</strong>
            <div style="display:flex; flex-direction:column; gap:8px;">
              ${corrs
                .map(
                  (c) => `
                <div style="padding:11px 14px; border-radius:13px; background:var(--bg-canvas); border:1px solid var(--border-hairline); font-size:13.5px;">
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
            ? `
          <div style="margin-top:16px; padding:16px 18px; border-radius:16px; background:linear-gradient(135deg, var(--indigo-soft), var(--purple-soft)); border:1px solid var(--border-strong);">
            <strong style="display:block; margin-bottom:6px; font-size:14.5px;">✦ Как звучал бы фрагмент в научной статье (C1 Upgrade)</strong>
            <div style="font-size:14.5px; line-height:1.6;">${escapeHtml(ev.upgraded_excerpt)}</div>
          </div>`
            : ""
        }
      </div>`;
  }

  function draw() {
    if (activeTask) {
      const words = countWords(draftText);
      const paras = countParagraphs(draftText);
      const inRange = words >= activeTask.min_words && words <= activeTask.max_words * 1.15;
      const pb = payload.phrasebank || [];
      const curGroup = pb[activePhraseGroup] || pb[0];

      root.innerHTML = `
        <div class="page-header" style="margin-bottom:16px;">
          <div>
            <button class="btn ghost sm" id="back-to-roadmap" style="padding-left:0; margin-bottom:6px;">← Все этапы письма</button>
            <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin-bottom:4px;">
              <span class="pill indigo">${escapeHtml(activeTask.stage_label)}</span>
              <span class="pill purple">${escapeHtml(activeTask.level)}</span>
              <span class="pill ${inRange ? "green" : "blue"}" id="live-word-pill">Слов: ${words} / ${activeTask.min_words}–${activeTask.max_words}</span>
            </div>
            <h1 class="page-title" style="font-size:24px;">${escapeHtml(activeTask.title)}</h1>
          </div>
          <span class="pill ${hasGemini ? "green" : "orange"}">${hasGemini ? "✦ Gemini C1 Проверка" : "⚡ Автономный разбор (+ Gemini в настройках)"}</span>
        </div>

        <div class="grid-dashboard">
          <!-- Left: Writing Workspace -->
          <div>
            <div class="card" style="padding:22px;">
              <p style="margin:0 0 14px; font-size:14.5px; color:var(--text-secondary);">${escapeHtml(activeTask.prompt_ru)}</p>

              ${
                activeTask.id.endsWith("_custom")
                  ? `
                <label class="field" style="margin-bottom:14px;">
                  <span>Тема вашего эссе или раздела работы</span>
                  <input type="text" id="custom-topic-input" value="${escapeHtml(customTopic)}" placeholder="Например: Introduction — Attention Mechanisms in Time-Series Forecasting" />
                </label>`
                  : ""
              }

              <textarea class="answer-textarea" id="writing-editor" style="min-height:290px; font-size:15.5px; line-height:1.65;" placeholder="Пишите связный академический текст здесь... Разделяйте абзацы пустой строкой (Enter × 2).">${escapeHtml(draftText)}</textarea>

              ${
                lang === "de"
                  ? `<div class="umlaut-bar">
                      ${["ä", "ö", "ü", "ß", "Ä", "Ö", "Ü"].map((ch) => `<button type="button" class="umlaut-key" data-umlaut="${ch}">${ch}</button>`).join("")}
                    </div>`
                  : ""
              }

              <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-top:14px;">
                <div style="display:flex; gap:10px; align-items:center; font-size:13px; color:var(--text-secondary);">
                  <span id="live-para-count">Абзацев: ${paras}</span>
                  <button type="button" class="btn ghost sm" id="toggle-outline-btn">${showOutline ? "Скрыть план" : "🧭 Показать структуру (Outline)"}</button>
                </div>
                <button class="btn primary lg" id="submit-writing-btn" ${evaluating ? "disabled" : ""}>
                  ${evaluating ? "Проверяем академический стиль..." : "Проверить и сохранить в портфолио"}
                </button>
              </div>

              ${
                showOutline && activeTask.sample_outline
                  ? `<div style="margin-top:14px; padding:13px 15px; border-radius:14px; background:var(--bg-canvas); border:1px solid var(--border-hairline); font-size:13.5px; white-space:pre-line; color:var(--text-secondary);">
                      <strong style="color:var(--text-primary); display:block; margin-bottom:4px;">Рекомендуемая структура:</strong>${escapeHtml(activeTask.sample_outline)}
                    </div>`
                  : ""
              }
            </div>

            ${renderEvaluationBlock(evaluation)}
          </div>

          <!-- Right: Checklist & Click-to-Insert Academic Phrasebank -->
          <div style="display:flex; flex-direction:column; gap:16px;">
            <div class="card">
              <div class="section-title"><span>Чек-лист этапа</span></div>
              <div style="display:flex; flex-direction:column; gap:9px; font-size:13.5px;">
                ${(activeTask.checklist || [])
                  .map(
                    (c, i) => `
                  <label style="display:flex; align-items:flex-start; gap:9px; cursor:pointer;">
                    <input type="checkbox" style="margin-top:3px;" id="chk-${i}" />
                    <span>${escapeHtml(c)}</span>
                  </label>`
                  )
                  .join("")}
              </div>
            </div>

            <div class="card">
              <div class="section-title">
                <span>Academic Phrasebank</span>
                <span class="pill blue">Клик → вставить</span>
              </div>
              <div style="display:flex; gap:6px; flex-wrap:wrap; margin-bottom:10px;">
                ${pb
                  .map(
                    (g, i) =>
                      `<button type="button" class="chip-btn ${i === activePhraseGroup ? "active" : ""}" data-pb-group="${i}">${escapeHtml(g.group.split("(")[0].trim())}</button>`
                  )
                  .join("")}
              </div>
              <div style="display:flex; flex-direction:column; gap:7px;">
                ${(curGroup?.phrases || [])
                  .map(
                    (ph) => `
                  <button type="button" class="scenario-btn" style="padding:9px 12px; font-size:13px;" data-insert-phrase="${escapeHtml(ph)}">
                    <span>+ ${escapeHtml(ph)}</span>
                  </button>`
                  )
                  .join("")}
              </div>
            </div>
          </div>
        </div>
      `;

      const editor = root.querySelector("#writing-editor");
      editor?.addEventListener("input", () => {
        draftText = editor.value;
        const wc = countWords(draftText);
        const pc = countParagraphs(draftText);
        const pill = root.querySelector("#live-word-pill");
        if (pill) {
          pill.textContent = `Слов: ${wc} / ${activeTask.min_words}–${activeTask.max_words}`;
          pill.className = `pill ${wc >= activeTask.min_words && wc <= activeTask.max_words * 1.15 ? "green" : "blue"}`;
        }
        const pEl = root.querySelector("#live-para-count");
        if (pEl) pEl.textContent = `Абзацев: ${pc}`;
      });

      root.querySelector("#custom-topic-input")?.addEventListener("input", (e) => {
        customTopic = e.target.value;
      });

      root.querySelectorAll("[data-umlaut]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const ch = btn.getAttribute("data-umlaut");
          const s = editor.selectionStart;
          const e = editor.selectionEnd;
          editor.value = editor.value.slice(0, s) + ch + editor.value.slice(e);
          draftText = editor.value;
          editor.focus();
          editor.setSelectionRange(s + ch.length, s + ch.length);
        });
      });

      root.querySelectorAll("[data-pb-group]").forEach((btn) => {
        btn.addEventListener("click", () => {
          activePhraseGroup = Number(btn.getAttribute("data-pb-group"));
          draw();
        });
      });

      root.querySelectorAll("[data-insert-phrase]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const phrase = btn.getAttribute("data-insert-phrase");
          const start = editor.selectionStart ?? editor.value.length;
          const end = editor.selectionEnd ?? editor.value.length;
          const prefix = start > 0 && !/\s$/.test(editor.value.slice(0, start)) ? " " : "";
          editor.value = editor.value.slice(0, start) + prefix + phrase + " " + editor.value.slice(end);
          draftText = editor.value;
          editor.dispatchEvent(new Event("input"));
          editor.focus();
          toast("Фраза вставлена в текст");
        });
      });

      root.querySelector("#toggle-outline-btn")?.addEventListener("click", () => {
        showOutline = !showOutline;
        draw();
      });

      root.querySelector("#back-to-roadmap")?.addEventListener("click", async () => {
        activeTask = null;
        evaluation = null;
        await reloadData();
        draw();
      });

      root.querySelector("#submit-writing-btn")?.addEventListener("click", async () => {
        if (!draftText.trim()) {
          toast("Сначала напишите текст в редакторе");
          return;
        }
        evaluating = true;
        draw();
        try {
          const res = await api.evaluateWriting({
            language_code: lang,
            task_id: activeTask.id,
            custom_topic: customTopic,
            text: draftText,
          });
          evaluation = res.evaluation;
          toast(`Работа проверена и сохранена! Оценка: ${evaluation.overall_score}/100`);
          await reloadData();
          refresh({ silent: true });
        } catch (err) {
          toast(`Ошибка проверки: ${err.message}`);
        } finally {
          evaluating = false;
          draw();
        }
      });
      return;
    }

    // ---- Roadmap & Portfolio Hub ----
    const tasks = payload.tasks || [];
    const subs = payload.submissions || [];

    root.innerHTML = `
      <div class="page-header">
        <div>
          <h1 class="page-title">Академическое письмо и подготовка к Бакалаврской</h1>
          <p class="page-subtitle">Постепенный путь от связного абзаца (80 слов, B2) до научного Abstract, Methodology и большого эссе (500 слов, C1+)</p>
        </div>
        <div class="segmented" id="writing-hub-tabs">
          <button class="seg-btn ${activeTab === "roadmap" ? "active" : ""}" data-wt="roadmap">🎓 Маршрут B2 → C1+</button>
          <button class="seg-btn ${activeTab === "history" ? "active" : ""}" data-wt="history">📂 Мои работы (${subs.length})</button>
        </div>
      </div>

      ${
        activeTab === "roadmap"
          ? `
        <div class="grid-2" style="gap:16px;">
          ${tasks
            .map(
              (t) => `
            <div class="card interactive" style="display:flex; flex-direction:column; gap:10px;" data-open-wtask="${escapeHtml(t.id)}">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                <span class="pill ${t.stage <= 2 ? "blue" : t.stage <= 4 ? "indigo" : "purple"}">${escapeHtml(t.stage_label)}</span>
                <div style="display:flex; gap:6px; align-items:center;">
                  <span class="pill">${t.min_words}–${t.max_words} слов</span>
                  ${t.best_score > 0 ? `<span class="pill green">✓ ${t.best_score}/100</span>` : ""}
                </div>
              </div>
              <div style="font-size:17px; font-weight:700; letter-spacing:-0.015em;">${escapeHtml(t.title)}</div>
              <div style="font-size:13.5px; color:var(--text-secondary); flex:1;">${escapeHtml(t.subtitle)}</div>
              <div style="display:flex; justify-content:space-between; align-items:center; padding-top:8px; border-top:1px solid var(--border-hairline);">
                <span class="pill">${escapeHtml(t.level)}</span>
                <span style="color:var(--accent); font-weight:600; font-size:13.5px;">Открыть редактор →</span>
              </div>
            </div>`
            )
            .join("")}
        </div>`
          : subs.length
          ? `
        <div style="display:flex; flex-direction:column; gap:12px;">
          ${subs
            .map(
              (s) => `
            <div class="card" style="display:flex; flex-direction:column; gap:8px;">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                  <strong style="font-size:16px;">${escapeHtml(s.task_title)}</strong>
                  <span class="pill ${s.overall_score >= 82 ? "green" : "blue"}">${s.overall_score}/100</span>
                  <span class="pill">${s.word_count} слов</span>
                  <span class="pill purple">${escapeHtml(s.feedback?.estimated_cefr || s.level)}</span>
                </div>
                <div style="display:flex; gap:8px;">
                  <button class="btn secondary sm" data-reopen-sub="${s.id}">Открыть и улучшить</button>
                  <button class="icon-btn" style="width:30px; height:30px;" data-del-sub="${s.id}" title="Удалить">${ICONS.trash}</button>
                </div>
              </div>
              <p style="margin:0; font-size:13.5px; color:var(--text-secondary); display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden;">
                ${escapeHtml(s.text_content)}
              </p>
            </div>`
            )
            .join("")}
        </div>`
          : `<div class="card empty-card">
              <div style="font-size:38px; margin-bottom:8px;">✍️</div>
              <p>Здесь будет копиться ваше портфолио академических текстов — от первых абзацев B2 до разделов бакалаврской работы.</p>
              <button class="btn primary sm" id="start-stage-1">Начать с Этапа 1 (80–130 слов)</button>
            </div>`
      }
    `;

    root.querySelectorAll("#writing-hub-tabs .seg-btn").forEach((b) => {
      b.addEventListener("click", () => {
        activeTab = b.getAttribute("data-wt");
        draw();
      });
    });

    root.querySelectorAll("[data-open-wtask]").forEach((card) => {
      card.addEventListener("click", () => {
        const tid = card.getAttribute("data-open-wtask");
        activeTask = tasks.find((t) => t.id === tid) || null;
        draftText = "";
        customTopic = "";
        evaluation = null;
        showOutline = false;
        draw();
      });
    });

    root.querySelector("#start-stage-1")?.addEventListener("click", () => {
      activeTask = tasks[0] || null;
      draftText = "";
      evaluation = null;
      draw();
    });

    root.querySelectorAll("[data-reopen-sub]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sid = Number(btn.getAttribute("data-reopen-sub"));
        const sub = subs.find((x) => x.id === sid);
        if (!sub) return;
        activeTask = tasks.find((t) => t.id === sub.task_id) || tasks[tasks.length - 1];
        draftText = sub.text_content;
        customTopic = sub.task_title;
        evaluation = sub.feedback;
        draw();
      });
    });

    root.querySelectorAll("[data-del-sub]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        await api.deleteWritingSubmission(Number(btn.getAttribute("data-del-sub")));
        toast("Запись удалена из портфолио");
        await reloadData();
        draw();
      });
    });
  }

  draw();
}
