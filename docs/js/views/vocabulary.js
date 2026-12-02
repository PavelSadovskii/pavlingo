import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { speakText } from "../speech.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

export async function renderVocabulary(root, ctx) {
  const { data, params = {}, openWordModal, toast, refresh } = ctx;
  const lang = data.language;
  const settings = data.settings;
  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  const ttsRate = Number(settings.tts_rate || 1.0);

  let viewMode = params.startReview ? "review" : "list"; // 'list' | 'review'
  let filter = "all"; // all | due | mastered
  let activeTag = "";
  let searchQ = "";
  let vocabData = { items: [], tags: [], due_count: 0 };

  let reviewQueue = [];
  let reviewIdx = 0;
  let flipped = false;

  async function loadVocab() {
    vocabData = await api.getVocab({ lang, filter, tag: activeTag, q: searchQ });
    if (viewMode === "review") {
      const dueRes = await api.getVocab({ lang, filter: "due", tag: activeTag });
      reviewQueue = dueRes.items.length ? dueRes.items : vocabData.items.slice(0, 15);
      reviewIdx = 0;
      flipped = false;
    }
    draw();
  }

  function genderBadge(g) {
    if (!g) return "";
    const cls = g === "der" ? "gender-der" : g === "die" ? "gender-die" : g === "das" ? "gender-das" : "";
    return `<span class="pill ${cls}">${escapeHtml(g)}</span>`;
  }

  function draw() {
    if (viewMode === "review") {
      const card = reviewQueue[reviewIdx];
      if (!card) {
        root.innerHTML = `
          <div class="flashcard-stage">
            <div class="card empty-card">
              <div style="font-size:44px; margin-bottom:8px;">✨</div>
              <h2>Все карточки на сегодня повторены!</h2>
              <p>Интервальный алгоритм SM-2 запланировал следующие повторения.</p>
              <button class="btn primary" id="back-to-list" style="margin-top:14px;">Вернуться к словарю</button>
            </div>
          </div>`;
        root.querySelector("#back-to-list").addEventListener("click", () => {
          viewMode = "list";
          loadVocab();
        });
        refresh({ silent: true });
        return;
      }

      root.innerHTML = `
        <div class="flashcard-stage">
          <div class="practice-topbar">
            <button class="btn ghost sm" id="exit-srs">← К списку</button>
            <div class="practice-progress-wrap">
              <div class="progress-track"><div class="progress-fill" style="width:${Math.round((reviewIdx / reviewQueue.length) * 100)}%;"></div></div>
              <span style="font-size:13px; font-weight:700; color:var(--text-secondary); white-space:nowrap;">${reviewIdx + 1} / ${reviewQueue.length}</span>
            </div>
            <span class="pill blue">${escapeHtml(card.topic_tag)}</span>
          </div>

          <div class="flashcard" id="srs-card">
            <div style="display:flex; gap:6px; align-items:center;">
              ${genderBadge(card.gender)}
              ${card.part_of_speech ? `<span class="pill">${escapeHtml(card.part_of_speech)}</span>` : ""}
              <span class="pill indigo">${escapeHtml(card.level || "B1")}</span>
            </div>
            <div class="flashcard-term">${escapeHtml(card.term)}</div>
            ${card.ipa ? `<div class="flashcard-ipa">${escapeHtml(card.ipa)}</div>` : ""}
            <button class="chip-btn" id="srs-speak-btn">${ICONS.volume} Озвучить</button>

            ${
              flipped
                ? `
              <div style="width:100%; border-top:1px solid var(--border-hairline); margin-top:12px; padding-top:16px; display:flex; flex-direction:column; gap:8px;">
                <div class="flashcard-trans">${escapeHtml(card.translation_ru)}</div>
                ${card.plural_form ? `<div style="font-size:13px; color:var(--text-secondary);">Мн. ч.: <strong>${escapeHtml(card.plural_form)}</strong></div>` : ""}
                ${card.verb_forms ? `<div style="font-size:13px; color:var(--text-secondary);">Формы: <strong>${escapeHtml(card.verb_forms)}</strong></div>` : ""}
                ${
                  card.example_target
                    ? `<div style="background:var(--bg-canvas); padding:12px 14px; border-radius:13px; font-size:14px; margin-top:4px;">
                        <div>«${escapeHtml(card.example_target)}»</div>
                        ${card.example_ru ? `<div style="color:var(--text-secondary); margin-top:4px; font-size:13px;">${escapeHtml(card.example_ru)}</div>` : ""}
                      </div>`
                    : ""
                }
              </div>`
                : `<div style="margin-top:18px; color:var(--text-tertiary); font-size:13.5px;">Нажмите на карточку или Пробел, чтобы увидеть перевод</div>`
            }
          </div>

          ${
            flipped
              ? `
            <div class="srs-rating-grid">
              <button class="srs-btn again" data-q="1">Снова<small>Сегодня (1)</small></button>
              <button class="srs-btn hard" data-q="2">Трудно<small>1–2 дн (2)</small></button>
              <button class="srs-btn good" data-q="3">Хорошо<small>4+ дн (3)</small></button>
              <button class="srs-btn easy" data-q="4">Легко<small>7+ дн (4)</small></button>
            </div>`
              : `<button class="btn primary lg" id="reveal-card-btn" style="width:100%; margin-top:16px;">Показать перевод</button>`
          }
        </div>
      `;

      root.querySelector("#exit-srs").addEventListener("click", () => {
        viewMode = "list";
        loadVocab();
      });
      root.querySelector("#srs-speak-btn").addEventListener("click", (e) => {
        e.stopPropagation();
        speakText(card.term, { lang: ttsLang, rate: ttsRate });
      });
      root.querySelector("#srs-card").addEventListener("click", () => {
        if (!flipped) {
          flipped = true;
          draw();
        }
      });
      root.querySelector("#reveal-card-btn")?.addEventListener("click", () => {
        flipped = true;
        draw();
      });
      root.querySelectorAll("[data-q]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const q = Number(btn.getAttribute("data-q"));
          await api.reviewVocab(card.id, q);
          reviewIdx++;
          flipped = false;
          draw();
          if (reviewQueue[reviewIdx] && settings.auto_play_audio !== "false") {
            speakText(reviewQueue[reviewIdx].term, { lang: ttsLang, rate: ttsRate });
          }
        });
      });
      return;
    }

    // List mode
    root.innerHTML = `
      <div class="page-header">
        <div>
          <h1 class="page-title">Словарь и повторение (SRS)</h1>
          <p class="page-subtitle">Алгоритм SM-2 • Лексика JKU AI, математика, статистика, алгоритмы, связки и ваши слова</p>
        </div>
        <div style="display:flex; gap:10px; flex-wrap:wrap;">
          <button class="btn secondary" id="add-word-btn">${ICONS.plus} Добавить слово</button>
          <button class="btn primary" id="start-srs-btn">Повторять (${vocabData.due_count})</button>
        </div>
      </div>

      <div style="display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:14px;">
        <div class="segmented" id="vocab-filter">
          <button class="seg-btn ${filter === "all" ? "active" : ""}" data-f="all">Все слова</button>
          <button class="seg-btn ${filter === "due" ? "active" : ""}" data-f="due">К повтору (${vocabData.due_count})</button>
          <button class="seg-btn ${filter === "mastered" ? "active" : ""}" data-f="mastered">Освоено</button>
        </div>
        <input type="search" id="vocab-search" value="${escapeHtml(searchQ)}" placeholder="Поиск слова или перевода..."
          style="padding:9px 14px; border-radius:999px; border:1px solid var(--border-strong); background:var(--bg-elevated); color:var(--text-primary); min-width:240px; font-family:inherit; outline:none;" />
      </div>

      <!-- Topic Tag Chips -->
      <div style="display:flex; gap:7px; flex-wrap:wrap; margin-bottom:18px;">
        <button class="chip-btn ${activeTag === "" ? "active" : ""}" data-tag="">Все теги</button>
        ${vocabData.tags
          .map(
            (t) => `<button class="chip-btn ${activeTag === t.tag ? "active" : ""}" data-tag="${escapeHtml(t.tag)}">${escapeHtml(t.tag)} (${t.count})</button>`
          )
          .join("")}
      </div>

      ${
        vocabData.items.length
          ? `<div class="grid-3">
              ${vocabData.items
                .map(
                  (v) => `
                <div class="card" style="padding:16px; display:flex; flex-direction:column; gap:8px;">
                  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
                    <div>
                      <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                        ${genderBadge(v.gender)}
                        <strong style="font-size:16.5px;">${escapeHtml(v.term)}</strong>
                      </div>
                      ${v.ipa ? `<div class="flashcard-ipa" style="font-size:12.5px;">${escapeHtml(v.ipa)}</div>` : ""}
                    </div>
                    <div style="display:flex; gap:5px;">
                      <button class="icon-btn" style="width:30px; height:30px;" data-speak="${escapeHtml(v.term)}" title="Озвучить">${ICONS.volume}</button>
                      <button class="icon-btn" style="width:30px; height:30px;" data-del-word="${v.id}" title="Удалить">${ICONS.trash}</button>
                    </div>
                  </div>
                  <div style="font-weight:600; color:var(--accent); font-size:14.5px;">${escapeHtml(v.translation_ru)}</div>
                  ${v.example_target ? `<div style="font-size:13px; color:var(--text-secondary); font-style:italic;">«${escapeHtml(v.example_target)}»</div>` : ""}
                  <div style="margin-top:auto; padding-top:8px; border-top:1px solid var(--border-hairline); display:flex; justify-content:space-between; align-items:center; font-size:11.5px; color:var(--text-tertiary);">
                    <span class="pill" style="font-size:11px;">${escapeHtml(v.topic_tag)}</span>
                    <span>Повтор: ${escapeHtml(v.next_review_date)}</span>
                  </div>
                </div>`
                )
                .join("")}
            </div>`
          : `<div class="card empty-card">Ничего не найдено по текущему фильтру.</div>`
      }
    `;

    root.querySelector("#add-word-btn").addEventListener("click", () => {
      openWordModal({ topic_tag: activeTag || "Мои слова" }, () => loadVocab());
    });
    root.querySelector("#start-srs-btn").addEventListener("click", () => {
      viewMode = "review";
      loadVocab();
    });
    root.querySelectorAll("#vocab-filter .seg-btn").forEach((b) => {
      b.addEventListener("click", () => {
        filter = b.getAttribute("data-f");
        loadVocab();
      });
    });
    root.querySelectorAll("[data-tag]").forEach((b) => {
      b.addEventListener("click", () => {
        activeTag = b.getAttribute("data-tag");
        loadVocab();
      });
    });
    let searchTimer;
    root.querySelector("#vocab-search")?.addEventListener("input", (e) => {
      searchQ = e.target.value;
      clearTimeout(searchTimer);
      searchTimer = setTimeout(loadVocab, 180);
    });
    root.querySelectorAll("[data-speak]").forEach((b) => {
      b.addEventListener("click", () => speakText(b.getAttribute("data-speak"), { lang: ttsLang, rate: ttsRate }));
    });
    root.querySelectorAll("[data-del-word]").forEach((b) => {
      b.addEventListener("click", async () => {
        await api.deleteVocab(Number(b.getAttribute("data-del-word")));
        toast("Слово удалено из словаря");
        loadVocab();
        refresh({ silent: true });
      });
    });
  }

  // Keyboard shortcuts for SRS review (Space to flip, 1-4 to rate)
  const onKey = (e) => {
    if (viewMode !== "review") return;
    if (e.code === "Space" && !flipped) {
      e.preventDefault();
      flipped = true;
      draw();
    } else if (flipped && ["1", "2", "3", "4"].includes(e.key)) {
      root.querySelector(`[data-q="${e.key}"]`)?.click();
    }
  };
  window.addEventListener("keydown", onKey);
  ctx.onCleanup(() => window.removeEventListener("keydown", onKey));

  await loadVocab();
}
