import { api } from "../api.js";
import { ICONS } from "../icons.js";
import { speakText } from "../speech.js";
import { getWordStatusBadge, mountUnitQuizlet } from "../unit_quizlet.js";
import { syncWidgetToGist } from "../widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

export async function renderVocabulary(root, ctx) {
  const { data, params = {}, openWordModal, toast, refresh } = ctx;
  const lang = data.language;
  const settings = data.settings;
  const ttsLang = lang === "de" ? (settings.tts_accent_de || "de-DE") : (settings.tts_accent_en || "en-US");
  const ttsVoice = lang === "de" ? (settings.tts_voice_de || "") : (settings.tts_voice_en || "");
  const ttsRate = Number(settings.tts_rate || 1.0);

  let viewMode = params.startReview ? "review" : params.view === "list" ? "list" : "decks"; // 'decks' | 'list' | 'review'
  let filter = "all"; // all | due | mastered
  let activeTag = "";
  let searchQ = "";
  let deckLevelFilter = "all"; // all | B1 | B2 | C1 | other
  let selectedDeckTag = "";
  let activeQuizletMode = null;
  let quizletCleanup = null;
  let vocabData = { items: [], tags: [], due_count: 0 };
  let allLangVocab = [];

  let reviewQueue = [];
  let reviewIdx = 0;
  let flipped = false;

  async function loadVocab() {
    if (quizletCleanup) {
      quizletCleanup();
      quizletCleanup = null;
    }
    const [filteredRes, fullRes] = await Promise.all([
      api.getVocab({ lang, filter, tag: activeTag, q: searchQ }),
      api.getVocab({ lang, filter: "all" }),
    ]);
    vocabData = filteredRes;
    allLangVocab = fullRes.items || [];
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
              <button class="srs-btn again" data-q="1">Снова<small>1–2 дн (1)</small></button>
              <button class="srs-btn hard" data-q="2">Трудно<small>2–4 дн (2)</small></button>
              <button class="srs-btn good" data-q="3">Хорошо<small>7→14→30 дн (3)</small></button>
              <button class="srs-btn easy" data-q="5">Уже знаю<small>60 дн (4)</small></button>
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
        speakText(card.term, { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice });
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
          refresh({ silent: true }).catch(() => {});
          syncWidgetToGist(lang).catch(() => {});
          reviewIdx++;
          flipped = false;
          draw();
          if (reviewQueue[reviewIdx] && settings.auto_play_audio !== "false") {
            speakText(reviewQueue[reviewIdx].term, { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice });
          }
        });
      });
      return;
    }

    // =========================================================================
    // OXFORD B1-C1 & THEMATIC QUIZLET DECKS VIEW
    // =========================================================================
    if (viewMode === "decks") {
      const todayIso = new Date().toISOString().slice(0, 10);

      // Single Deck Detail / Live Quizlet Session
      if (selectedDeckTag) {
        const deckWords = allLangVocab.filter((v) => v.topic_tag === selectedDeckTag);
        const learnedCnt = deckWords.filter((v) => Number(v.interval_days || 0) >= 7).length;
        const dueCnt = deckWords.filter((v) => !v.last_reviewed_at || (v.next_review_date || "") <= todayIso).length;

        if (activeQuizletMode) {
          root.innerHTML = `
            <div class="page-header" style="margin-bottom:14px;">
              <div>
                <h1 class="page-title" style="font-size:22px;">🃏 ${escapeHtml(selectedDeckTag)}</h1>
                <p class="page-subtitle">Quizlet-тренажёр · Интервалы 7 → 14 → 30 → 60 дн. · «✓ Уже знаю» пропускает слово на 60 дн.</p>
              </div>
            </div>
            <div id="vocab-deck-qz-stage"></div>`;

          const stage = root.querySelector("#vocab-deck-qz-stage");
          if (stage) {
            if (quizletCleanup) quizletCleanup();
            quizletCleanup = mountUnitQuizlet(stage, {
              words: deckWords,
              lang,
              settings,
              initialMode: activeQuizletMode,
              sessionSize: 12,
              onWordUpdated: (updatedCard) => {
                const hit = allLangVocab.find((x) => x.id === updatedCard.id);
                if (hit) Object.assign(hit, updatedCard);
              },
              onStatsChanged: () => refresh({ silent: true }).catch(() => {}),
              onExit: () => {
                activeQuizletMode = null;
                quizletCleanup = null;
                draw();
                window.scrollTo(0, 0);
              },
              toast,
            });
          }
          return;
        }

        root.innerHTML = `
          <div class="page-header" style="margin-bottom:14px;">
            <div>
              <button class="btn ghost sm" id="deck-back-btn" style="padding-left:0; margin-bottom:4px;">← Все колоды Oxford и темы</button>
              <div style="display:flex; gap:7px; flex-wrap:wrap; align-items:center; margin-bottom:6px;">
                <span class="pill indigo">🃏 Quizlet-колода</span>
                <span class="pill ${learnedCnt >= deckWords.length && deckWords.length > 0 ? "green" : "blue"}">Освоено: ${learnedCnt} / ${deckWords.length}</span>
                ${dueCnt > 0 ? `<span class="pill orange">⏰ Осталось выучить: ${dueCnt}</span>` : `<span class="pill green">✓ Вся колода освоена!</span>`}
              </div>
              <h1 class="page-title">${escapeHtml(selectedDeckTag)}</h1>
              <p class="page-subtitle">Отметь знакомые слова кнопкой <strong>«✓ Уже знаю»</strong> (уйдут на 60 дн.), а остальные прогоняй в Quizlet-миксе порциями по 12 слов.</p>
            </div>
          </div>

          <section class="card tb-section" style="margin-bottom:18px;">
            <div class="qz-launch-bar">
              <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <button type="button" class="btn primary lg" id="deck-start-qz-learn">📖 Сначала выучить (6 слов) → сразу упражнения</button>
                <button type="button" class="btn secondary lg" id="deck-start-qz-mix">🚀 Сразу Quizlet-микс (${Math.min(12, deckWords.length)} слов)</button>
              </div>
              <div class="qz-mode-strip" style="margin:0;">
                <button type="button" class="chip-btn" data-deck-qz="cloze_ctx">🧩 Вставка в фразу</button>
                <button type="button" class="chip-btn" data-deck-qz="mc_en_ru">🇬🇧→🇷🇺 Выбор (EN→RU)</button>
                <button type="button" class="chip-btn" data-deck-qz="mc_ru_en">🇷🇺→🇬🇧 Выбор (RU→EN)</button>
                <button type="button" class="chip-btn" data-deck-qz="write_en">⌨️ Написать (RU→EN)</button>
                <button type="button" class="chip-btn" data-deck-qz="write_ru">✍️ Перевести (EN→RU)</button>
                <button type="button" class="chip-btn" data-deck-qz="flashcard">🃏 Карточки (Flip)</button>
              </div>
            </div>

            <div class="qz-word-list">
              ${deckWords
                .map((vw, idx) => {
                  const st = getWordStatusBadge(vw);
                  const isKnown = Number(vw.interval_days || 0) >= 30;
                  return `
                <div class="qz-word-row">
                  <div style="flex:1; min-width:0;">
                    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                      <strong style="font-size:15.5px;">${escapeHtml(vw.term)}</strong>
                      ${vw.part_of_speech ? `<span style="font-size:11.5px; color:var(--text-tertiary);">${escapeHtml(vw.part_of_speech)}</span>` : ""}
                      <span class="pill" style="font-size:10.5px;">${escapeHtml(vw.level || "B2")}</span>
                    </div>
                    <div style="font-size:13.5px; color:var(--accent); font-weight:600; margin-top:2px;">${escapeHtml(vw.translation_ru)}</div>
                    ${vw.example_target ? `<div style="font-size:12.5px; color:var(--text-secondary); margin-top:3px;">${escapeHtml(vw.example_target)}${vw.example_ru ? ` — <span style="opacity:0.85;">${escapeHtml(vw.example_ru)}</span>` : ""}</div>` : ""}
                  </div>
                  <div style="display:flex; align-items:center; gap:6px; flex-shrink:0; flex-wrap:wrap;">
                    <button type="button" class="chip-btn" data-deck-say="${idx}" style="padding:4px 9px;">🔊</button>
                    ${
                      !isKnown
                        ? `<button type="button" class="chip-btn" data-deck-know="${vw.id}" style="padding:4px 9px; color:var(--green); font-weight:700;">✓ Уже знаю</button>`
                        : ""
                    }
                    <span class="${st.cls}" style="font-size:11.5px;">${st.text}</span>
                  </div>
                </div>`;
                })
                .join("")}
            </div>
          </section>`;

        root.querySelector("#deck-back-btn")?.addEventListener("click", () => {
          selectedDeckTag = "";
          draw();
        });
        root.querySelector("#deck-start-qz-learn")?.addEventListener("click", () => {
          activeQuizletMode = "learn";
          draw();
          window.scrollTo(0, 0);
        });
        root.querySelector("#deck-start-qz-mix")?.addEventListener("click", () => {
          activeQuizletMode = "mix";
          draw();
          window.scrollTo(0, 0);
        });
        root.querySelectorAll("[data-deck-qz]").forEach((b) => {
          b.addEventListener("click", () => {
            activeQuizletMode = b.getAttribute("data-deck-qz");
            draw();
            window.scrollTo(0, 0);
          });
        });
        root.querySelectorAll("[data-deck-say]").forEach((b) => {
          b.addEventListener("click", () => {
            const vw = deckWords[Number(b.getAttribute("data-deck-say"))];
            if (vw) speakText(vw.term, { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice });
          });
        });
        root.querySelectorAll("[data-deck-know]").forEach((b) => {
          b.addEventListener("click", async () => {
            const id = Number(b.getAttribute("data-deck-know"));
            const res = await api.reviewVocab(id, 5);
            if (res?.item) {
              const hit = allLangVocab.find((x) => x.id === id);
              if (hit) Object.assign(hit, res.item);
            }
            refresh({ silent: true }).catch(() => {});
            syncWidgetToGist(lang).catch(() => {});
            toast("✓ Отмечено как «Уже знаю» (пропущено на 60 дн.)");
            draw();
          });
        });
        return;
      }

      // Deck Catalog Overview
      const deckMap = new Map();
      for (const v of allLangVocab) {
        const tag = v.topic_tag || "Общее";
        if (!deckMap.has(tag)) deckMap.set(tag, []);
        deckMap.get(tag).push(v);
      }
      const allDecks = Array.from(deckMap.entries()).map(([tag, list]) => {
        const isOxford = tag.startsWith("Oxford ");
        const lvl = tag.includes("C2")
          ? "C2"
          : tag.includes("C1")
          ? "C1"
          : tag.includes("B2")
          ? "B2"
          : tag.includes("B1")
          ? "B1"
          : tag.includes("A2")
          ? "A2"
          : (list[0]?.level || "B2");
        const learned = list.filter((x) => Number(x.interval_days || 0) >= 7).length;
        const pct = list.length ? Math.round((learned / list.length) * 100) : 0;
        return { tag, list, isOxford, lvl, learned, total: list.length, pct };
      });
      const oxfordDecks = allDecks.filter((d) => d.isOxford);
      const otherDecks = allDecks.filter((d) => !d.isOxford && d.total >= 4).sort((a, b) => b.total - a.total);
      const filteredOxford =
        deckLevelFilter === "all"
          ? oxfordDecks
          : oxfordDecks.filter((d) => d.tag.includes(deckLevelFilter) || d.lvl === deckLevelFilter);
      const oxTotal = oxfordDecks.reduce((s, d) => s + d.total, 0);
      const oxLearned = oxfordDecks.reduce((s, d) => s + d.learned, 0);

      root.innerHTML = `
        <div class="page-header">
          <div>
            <h1 class="page-title">Словарь и колоды Oxford (Quizlet)</h1>
            <p class="page-subtitle">Всего в базе: <strong>${allLangVocab.length} слов</strong> • Интервалы SRS: <strong>7 → 14 → 30 → 60 дн.</strong> • Пропуск знакомых в 1 клик</p>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn secondary" id="add-word-btn">${ICONS.plus} Добавить слово</button>
            <button class="btn primary" id="start-srs-btn">Повторять (${vocabData.due_count})</button>
          </div>
        </div>

        <div style="display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:18px;">
          <div class="segmented" id="vocab-view-tabs">
            <button class="seg-btn active" data-vmode="decks">📚 Колоды Oxford (${allDecks.length})</button>
            <button class="seg-btn" data-vmode="list">📋 Все слова (${allLangVocab.length})</button>
            <button class="seg-btn" data-vmode="review">🃏 Карточки SRS (${vocabData.due_count})</button>
          </div>
          ${
            oxfordDecks.length
              ? `<div class="segmented" id="oxford-lvl-filter">
                  <button class="seg-btn ${deckLevelFilter === "all" ? "active" : ""}" data-dlvl="all">Все (${oxfordDecks.length})</button>
                  <button class="seg-btn ${deckLevelFilter === "A2" ? "active" : ""}" data-dlvl="A2">A2</button>
                  <button class="seg-btn ${deckLevelFilter === "B1" ? "active" : ""}" data-dlvl="B1">B1</button>
                  <button class="seg-btn ${deckLevelFilter === "B2" ? "active" : ""}" data-dlvl="B2">B2</button>
                  <button class="seg-btn ${deckLevelFilter === "C1" ? "active" : ""}" data-dlvl="C1">C1</button>
                  <button class="seg-btn ${deckLevelFilter === "C2" ? "active" : ""}" data-dlvl="C2">C2</button>
                </div>`
              : ""
          }
        </div>

        ${
          filteredOxford.length
            ? `
          <div class="section-title">
            <span>🎓 Тематические колоды Oxford 3000 / 5000 (A2–C2)</span>
            <span class="pill indigo">Освоено ${oxLearned} / ${oxTotal} слов</span>
          </div>
          <div class="grid-3" style="margin-bottom:26px;">
            ${filteredOxford
              .map(
                (d) => `
              <div class="card interactive" style="padding:17px; display:flex; flex-direction:column; gap:10px;" data-open-deck="${escapeHtml(d.tag)}">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                  <span class="pill ${d.lvl === "C2" ? "orange" : d.lvl === "C1" ? "purple" : d.lvl === "B2" ? "indigo" : "blue"}">${escapeHtml(d.lvl)}</span>
                  <span style="font-size:12.5px; font-weight:700; color:var(--text-secondary);">${d.learned} / ${d.total} слов</span>
                </div>
                <strong style="font-size:16px; line-height:1.3;">${escapeHtml(d.tag.replace(/^Oxford [A-Z0-9–-]+\s*·\s*/i, ""))}</strong>
                <div style="font-size:12.5px; color:var(--text-secondary); line-height:1.4; flex:1;">
                  ${escapeHtml(d.list.slice(0, 5).map((x) => x.term).join(", "))}…
                </div>
                <div class="progress-track"><div class="progress-fill ${d.pct >= 100 ? "green" : ""}" style="width:${d.pct}%;"></div></div>
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; margin-top:2px;">
                  <button type="button" class="btn primary sm" data-quick-deck-qz="${escapeHtml(d.tag)}">🚀 Учить Quizlet</button>
                  <span style="font-size:12px; color:var(--text-tertiary); white-space:nowrap;">Слова →</span>
                </div>
              </div>`
              )
              .join("")}
          </div>`
            : ""
        }

        ${
          otherDecks.length
            ? `
          <div class="section-title">
            <span>⚡ JKU AI, Коллокации, Идиомы и Фразовые глаголы</span>
            <span class="pill blue">${otherDecks.length} колод</span>
          </div>
          <div class="grid-3">
            ${otherDecks
              .map(
                (d) => `
              <div class="card interactive" style="padding:16px; display:flex; flex-direction:column; gap:9px;" data-open-deck="${escapeHtml(d.tag)}">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                  <span class="pill">${escapeHtml(d.lvl)}</span>
                  <span style="font-size:12px; font-weight:700; color:var(--text-secondary);">${d.learned} / ${d.total}</span>
                </div>
                <strong style="font-size:15px; line-height:1.3;">${escapeHtml(d.tag)}</strong>
                <div class="progress-track"><div class="progress-fill ${d.pct >= 100 ? "green" : ""}" style="width:${d.pct}%;"></div></div>
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                  <button type="button" class="btn secondary sm" data-quick-deck-qz="${escapeHtml(d.tag)}">🚀 Quizlet</button>
                  <span style="font-size:12px; color:var(--text-tertiary);">Список →</span>
                </div>
              </div>`
              )
              .join("")}
          </div>`
            : ""
        }`;

      root.querySelector("#add-word-btn")?.addEventListener("click", () => {
        openWordModal({ topic_tag: "Мои слова" }, () => loadVocab());
      });
      root.querySelector("#start-srs-btn")?.addEventListener("click", () => {
        viewMode = "review";
        loadVocab();
      });
      root.querySelectorAll("#vocab-view-tabs .seg-btn").forEach((b) => {
        b.addEventListener("click", () => {
          const m = b.getAttribute("data-vmode");
          if (m && m !== viewMode) {
            viewMode = m;
            loadVocab();
          }
        });
      });
      root.querySelectorAll("#oxford-lvl-filter .seg-btn").forEach((b) => {
        b.addEventListener("click", () => {
          deckLevelFilter = b.getAttribute("data-dlvl") || "all";
          draw();
        });
      });
      root.querySelectorAll("[data-quick-deck-qz]").forEach((b) => {
        b.addEventListener("click", (e) => {
          e.stopPropagation();
          selectedDeckTag = b.getAttribute("data-quick-deck-qz") || "";
          activeQuizletMode = "mix";
          draw();
          window.scrollTo(0, 0);
        });
      });
      root.querySelectorAll("[data-open-deck]").forEach((card) => {
        card.addEventListener("click", () => {
          selectedDeckTag = card.getAttribute("data-open-deck") || "";
          activeQuizletMode = null;
          draw();
          window.scrollTo(0, 0);
        });
      });
      return;
    }

    // List mode
    const hasGemini = Boolean(settings.has_gemini_key && settings.ai_provider === "gemini");
    root.innerHTML = `
      <div class="page-header">
        <div>
          <h1 class="page-title">Словарь и повторение (SRS)</h1>
          <p class="page-subtitle">Всего слов: <strong>${allLangVocab.length}</strong> • Интервалы: <strong>7 → 14 → 30 → 60 дн.</strong> • Oxford B1–C1, JKU AI, коллокации и идиомы</p>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn secondary" id="gen-vocab-btn">${ICONS.sparkles} Сгенерировать (AI)</button>
          <button class="btn secondary" id="add-word-btn">${ICONS.plus} Добавить слово</button>
          <button class="btn primary" id="start-srs-btn">Повторять (${vocabData.due_count})</button>
        </div>
      </div>

      <div style="margin-bottom:14px;">
        <div class="segmented" id="vocab-view-tabs">
          <button class="seg-btn" data-vmode="decks">📚 Колоды Oxford (Quizlet)</button>
          <button class="seg-btn active" data-vmode="list">📋 Все слова (${allLangVocab.length})</button>
          <button class="seg-btn" data-vmode="review">🃏 Карточки SRS (${vocabData.due_count})</button>
        </div>
      </div>

      <!-- AI Vocabulary Generator Modal -->
      <div id="ai-vocab-modal" class="modal-backdrop" hidden>
        <div class="modal-sheet">
          <div class="modal-header">
            <h3>✦ Сгенерировать набор слов (AI)</h3>
            <button class="icon-btn" id="ai-vocab-close">✕</button>
          </div>
          <form id="ai-vocab-form" class="form-stack">
            ${
              !hasGemini
                ? `<div style="font-size:13px; color:var(--orange); background:var(--orange-soft); padding:10px 12px; border-radius:12px;">
                    Для генерации слов подключите ваш ключ Gemini API в разделе <strong>Настройки</strong>.
                  </div>`
                : ""
            }
            <label class="field">
              <span>Тема набора слов</span>
              <input type="text" id="aiv-topic" required placeholder="Например: Transformers & Attention / ML Interview / Сленг C1" />
            </label>
            <div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:-6px;">
              ${["Transformers & LLMs", "Linear Algebra Proofs", "Bayesian Networks", "ML Job Interview", "Academic Writing C1", "Everyday Idioms B2"]
                .map((p) => `<button type="button" class="chip-btn" data-aiv-preset="${p}">${p}</button>`)
                .join("")}
            </div>
            <div class="form-row-2">
              <label class="field">
                <span>Уровень CEFR</span>
                <select id="aiv-level">
                  <option value="B1">B1</option>
                  <option value="B2" selected>B2</option>
                  <option value="C1">C1</option>
                </select>
              </label>
              <label class="field">
                <span>Количество слов</span>
                <select id="aiv-count">
                  <option value="10">10 слов</option>
                  <option value="15" selected>15 слов</option>
                  <option value="20">20 слов</option>
                </select>
              </label>
            </div>
            <div class="modal-actions">
              <button type="button" class="btn secondary" id="ai-vocab-cancel">Отмена</button>
              <button type="submit" class="btn primary" id="ai-vocab-submit">Сгенерировать в словарь</button>
            </div>
          </form>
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
    root.querySelectorAll("#vocab-view-tabs .seg-btn").forEach((b) => {
      b.addEventListener("click", () => {
        const m = b.getAttribute("data-vmode");
        if (m && m !== viewMode) {
          viewMode = m;
          loadVocab();
        }
      });
    });

    const aiModal = root.querySelector("#ai-vocab-modal");
    const closeAiModal = () => { if (aiModal) aiModal.hidden = true; };
    root.querySelector("#gen-vocab-btn")?.addEventListener("click", () => {
      aiModal.hidden = false;
      root.querySelector("#aiv-topic")?.focus();
    });
    root.querySelector("#ai-vocab-close")?.addEventListener("click", closeAiModal);
    root.querySelector("#ai-vocab-cancel")?.addEventListener("click", closeAiModal);
    aiModal?.addEventListener("click", (e) => { if (e.target === aiModal) closeAiModal(); });
    root.querySelectorAll("[data-aiv-preset]").forEach((b) => {
      b.addEventListener("click", () => {
        root.querySelector("#aiv-topic").value = b.getAttribute("data-aiv-preset");
      });
    });
    root.querySelector("#ai-vocab-form")?.addEventListener("submit", async (e) => {
      e.preventDefault();
      const topic = root.querySelector("#aiv-topic").value.trim();
      const level = root.querySelector("#aiv-level").value;
      const count = Number(root.querySelector("#aiv-count").value || 15);
      const btn = root.querySelector("#ai-vocab-submit");
      btn.disabled = true;
      btn.textContent = "Gemini создаёт карточки...";
      try {
        const res = await api.generateVocab({ language_code: lang, topic, level, count });
        toast(`Добавлено новых слов: ${res.added} (тема «${res.topic}»)`);
        closeAiModal();
        activeTag = res.topic;
        await loadVocab();
        refresh({ silent: true });
      } catch (err) {
        toast(`Ошибка: ${err.message}`);
        btn.disabled = false;
        btn.textContent = "Сгенерировать в словарь";
      }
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
      b.addEventListener("click", () => speakText(b.getAttribute("data-speak"), { lang: ttsLang, rate: ttsRate, voiceName: ttsVoice }));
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
  ctx.onCleanup(() => {
    window.removeEventListener("keydown", onKey);
    if (quizletCleanup) quizletCleanup();
  });

  await loadVocab();
}
