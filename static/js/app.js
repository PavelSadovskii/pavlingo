import { api } from "./api.js";
import { hydrateIcons, ICONS } from "./icons.js";
import { configureSpeech, speakText } from "./speech.js";
import { renderChat } from "./views/chat.js";
import { renderCourses } from "./views/courses.js";
import { renderDailyQuest } from "./views/daily.js";
import { renderDashboard } from "./views/dashboard.js";
import { renderErrors } from "./views/errors.js";
import { renderPractice } from "./views/practice.js";
import { renderSettings } from "./views/settings.js";
import { renderStudio } from "./views/studio.js";
import { renderVocabulary } from "./views/vocabulary.js";
import { renderWriting } from "./views/writing.js";
import { openSrsWarmupModal } from "./srs_warmup.js";
import { getLastCloudSyncLabel, syncCloudAll, updateAppBadge } from "./widget_sync.js";

const state = {
  route: "dashboard",
  params: {},
  language: "en",
  data: null,
  cleanupFn: null,
  wordModalCallback: null,
};

const ROUTES = {
  dashboard: renderDashboard,
  daily: renderDailyQuest,
  courses: renderCourses,
  practice: renderPractice,
  writing: renderWriting,
  chat: renderChat,
  vocabulary: renderVocabulary,
  errors: renderErrors,
  studio: renderStudio,
  settings: renderSettings,
};

function toast(msg) {
  const root = document.getElementById("toast-root");
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  root.appendChild(el);
  setTimeout(() => {
    el.style.opacity = "0";
    el.style.transition = "opacity 0.25s";
    setTimeout(() => el.remove(), 260);
  }, 3000);
}

function resolveTheme(themePref) {
  if (themePref === "dark") return "dark";
  if (themePref === "light") return "light";
  return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function applySettings(settings) {
  if (!settings) return;
  configureSpeech(settings);
  const brand = settings.brand_name || "Pavlingo";
  document.title = `${brand} — Personal Language Studio`;
  document.getElementById("sidebar-brand-name").textContent = brand;
  document.getElementById("mobile-brand-name").textContent = brand;
  const appleMeta = document.querySelector('meta[name="apple-mobile-web-app-title"]');
  if (appleMeta) appleMeta.setAttribute("content", brand);

  const effectiveTheme = resolveTheme(settings.theme || "system");
  document.documentElement.setAttribute("data-theme", effectiveTheme);
  const qIcon = document.getElementById("theme-quick-icon");
  if (qIcon) qIcon.innerHTML = effectiveTheme === "dark" ? ICONS.sun : ICONS.moon;

  // AI Status Indicator
  const dot = document.getElementById("ai-status-dot");
  const label = document.getElementById("ai-status-label");
  if (settings.has_gemini_key && settings.ai_provider === "gemini") {
    dot.classList.add("live");
    label.textContent = "Gemini API Live";
  } else if (settings.ai_provider === "ollama") {
    dot.classList.add("live");
    label.textContent = `Ollama: ${settings.ollama_model || "local"}`;
  } else {
    dot.classList.remove("live");
    label.textContent = "Smart Offline";
  }

  // Cloud Sync button indicator
  const hasGist = Boolean((settings.widget_gist_token || "").trim() || settings.has_gist_token);
  const lastSync = getLastCloudSyncLabel();
  for (const id of ["cloud-sync-btn", "mobile-sync-btn"]) {
    const btn = document.getElementById(id);
    if (!btn) continue;
    btn.style.opacity = hasGist ? "1" : "0.52";
    btn.title = hasGist
      ? `Облачная синхронизация Mac ↔ iPhone${lastSync ? ` (обновлено: ${lastSync})` : ""}`
      : "Подключить синхронизацию Mac ↔ iPhone (Настройки)";
  }
}

function updateNavChrome() {
  document.querySelectorAll("[data-route]").forEach((btn) => {
    btn.classList.toggle("active", btn.getAttribute("data-route") === state.route);
  });

  document.querySelectorAll(".lang-pill").forEach((p) => {
    p.classList.toggle("active", p.getAttribute("data-lang") === state.language);
  });
  const mLang = document.getElementById("mobile-lang-toggle");
  if (mLang) mLang.textContent = state.language === "de" ? "🇩🇪 DE" : "🇬🇧 EN";

  if (state.data) {
    if (state.data.goal_progress) updateAppBadge(state.data.goal_progress);
    const dailyBadge = document.getElementById("nav-badge-daily");
    if (dailyBadge && state.data.goal_progress) {
      const gp = state.data.goal_progress;
      const isDone = Boolean(gp.daily_completed || gp.day_credited);
      dailyBadge.textContent = gp.daily_completed ? "✓" : isDone ? `✓ ${gp.daily_done}` : `${gp.daily_done}/${gp.daily_target}`;
      dailyBadge.hidden = false;
      dailyBadge.classList.toggle("done", isDone);
    }
    const srsBadge = document.getElementById("nav-badge-srs");
    const errBadge = document.getElementById("nav-badge-errors");
    if (srsBadge) {
      srsBadge.textContent = state.data.stats.vocab_due;
      srsBadge.hidden = state.data.stats.vocab_due <= 0;
    }
    if (errBadge) {
      errBadge.textContent = state.data.stats.active_errors;
      errBadge.hidden = state.data.stats.active_errors <= 0;
    }
  }
}

function openWordModal(prefill = {}, onSaved = null) {
  state.wordModalCallback = onSaved;
  document.getElementById("wm-term").value = prefill.term || "";
  document.getElementById("wm-trans").value = prefill.translation_ru || "";
  document.getElementById("wm-tag").value = prefill.topic_tag || "Мои слова";
  document.getElementById("wm-meta").value = prefill.gender || prefill.part_of_speech || "";
  document.getElementById("wm-example").value = prefill.example_target || "";
  document.getElementById("word-modal").hidden = false;
  document.getElementById("wm-term").focus();
}

function closeWordModal() {
  document.getElementById("word-modal").hidden = true;
}

async function refresh({ silent = false } = {}) {
  state.data = await api.bootstrap(state.language);
  applySettings(state.data.settings);
  updateNavChrome();
  if (!silent) {
    await renderCurrentView();
  }
}

async function renderCurrentView() {
  if (state.cleanupFn) {
    try { state.cleanupFn(); } catch (_) {}
    state.cleanupFn = null;
  }
  const root = document.getElementById("view-root");
  const viewFn = ROUTES[state.route] || renderDashboard;
  await viewFn(root, {
    data: state.data,
    params: state.params,
    navigate,
    refresh,
    toast,
    applySettings,
    openWordModal,
    onCleanup: (fn) => { state.cleanupFn = fn; },
  });
  hydrateIcons(root);
}

async function navigate(route, params = {}) {
  state.route = ROUTES[route] ? route : "dashboard";
  state.params = params;
  updateNavChrome();
  window.scrollTo({ top: 0, behavior: "instant" });
  state.data = await api.bootstrap(state.language);
  applySettings(state.data.settings);
  updateNavChrome();
  await renderCurrentView();
  window.scrollTo(0, 0);
  document.documentElement.scrollTop = 0;
  document.body.scrollTop = 0;
}

async function switchLanguage(lang) {
  if (lang === state.language) return;
  state.language = lang;
  await api.saveSettings({ active_language: lang });
  toast(lang === "de" ? "Язык переключён на 🇩🇪 Deutsch" : "Язык переключён на 🇬🇧 English");
  await navigate(state.route === "practice" ? "dashboard" : state.route);
}

async function init() {
  hydrateIcons(document);

  // Register PWA Service Worker
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("./sw.js").catch(() => {});
  }

  // Navigation listeners
  document.querySelectorAll("[data-route]").forEach((btn) => {
    btn.addEventListener("click", () => navigate(btn.getAttribute("data-route")));
  });

  document.getElementById("brand-header")?.addEventListener("click", () => navigate("settings"));

  document.querySelectorAll(".lang-pill").forEach((pill) => {
    pill.addEventListener("click", () => switchLanguage(pill.getAttribute("data-lang")));
  });
  document.getElementById("mobile-lang-toggle")?.addEventListener("click", () => {
    switchLanguage(state.language === "en" ? "de" : "en");
  });

  document.getElementById("theme-quick-toggle")?.addEventListener("click", async () => {
    const cur = document.documentElement.getAttribute("data-theme");
    const next = cur === "dark" ? "light" : "dark";
    const updated = await api.saveSettings({ theme: next });
    if (state.data) state.data.settings = updated;
    applySettings(updated);
    toast(next === "dark" ? "Тёмная тема включена" : "Светлая тема включена");
  });

  // 1-Tap Cloud Sync buttons (Desktop + Mobile)
  const triggerManualSync = async () => {
    const s = state.data?.settings || {};
    const hasGist = Boolean((s.widget_gist_token || "").trim() || s.has_gist_token);
    if (!hasGist) {
      navigate("settings", { focusSection: "widget" });
      toast("Подключите GitHub Gist внизу Настроек для авто-синхронизации Mac ↔ iPhone");
      return;
    }
    toast("☁️ Синхронизируем прогресс с облаком...");
    try {
      const res = await syncCloudAll(state.language, { force: true });
      if (res.ok) {
        await refresh();
        toast(
          res.pulledChanges > 0
            ? `☁️ Синхронизировано! Подтянуто обновлений: ${res.pulledChanges}`
            : "☁️ Прогресс полностью синхронизирован между устройствами!"
        );
      }
    } catch (err) {
      toast(`⚠️ Ошибка синхронизации: ${err.message}`);
    }
  };
  document.getElementById("cloud-sync-btn")?.addEventListener("click", triggerManualSync);
  document.getElementById("mobile-sync-btn")?.addEventListener("click", triggerManualSync);

  // Automatic background sync when returning to the app/tab
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState !== "visible") return;
    const s = state.data?.settings || {};
    if (!(s.widget_gist_token || "").trim() && !s.has_gist_token) return;
    syncCloudAll(state.language, { force: false })
      .then(async (res) => {
        if (res?.ok && res.pulledChanges > 0) {
          await refresh();
          toast("☁️ Прогресс обновлён с другого устройства");
        } else if (res?.ok) {
          applySettings(state.data?.settings);
        }
      })
      .catch(() => {});
  });

  // Word Modal events
  document.getElementById("word-modal-close")?.addEventListener("click", closeWordModal);
  document.getElementById("word-modal")?.addEventListener("click", (e) => {
    if (e.target.id === "word-modal") closeWordModal();
  });
  document.getElementById("wm-speak-btn")?.addEventListener("click", () => {
    const t = document.getElementById("wm-term").value.trim();
    if (t) speakText(t, { lang: state.language === "de" ? "de-DE" : "en-US" });
  });
  document.getElementById("word-modal-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const meta = document.getElementById("wm-meta").value.trim();
    const isGender = ["der", "die", "das"].includes(meta.toLowerCase());
    try {
      await api.addVocab({
        language_code: state.language,
        term: document.getElementById("wm-term").value.trim(),
        translation_ru: document.getElementById("wm-trans").value.trim(),
        topic_tag: document.getElementById("wm-tag").value.trim() || "Мои слова",
        gender: isGender ? meta.toLowerCase() : "",
        part_of_speech: isGender ? "noun" : meta,
        example_target: document.getElementById("wm-example").value.trim(),
      });
      toast("Слово сохранено в словарь (SRS)!");
      closeWordModal();
      await refresh({ silent: true });
      if (state.wordModalCallback) state.wordModalCallback();
    } catch (err) {
      toast(`Ошибка: ${err.message}`);
    }
  });

  // Initial load
  try {
    const initialSettings = await api.getSettings();
    state.language = initialSettings.active_language || "en";
    await refresh();

    // Automatic cloud sync on startup (lossless two-way merge via secret GitHub Gist)
    if ((initialSettings.widget_gist_token || "").trim() || initialSettings.has_gist_token) {
      syncCloudAll(state.language, { force: true })
        .then(async (res) => {
          if (res?.ok && res.pulledChanges > 0) {
            await refresh();
            toast("☁️ Прогресс синхронизирован с другим устройством");
          } else if (res?.ok) {
            applySettings(state.data?.settings);
          }
        })
        .catch(() => {});
    }

    // Auto-launch Quizlet-style SRS Memory Warm-up once per session if already-studied items are due
    const dueWarmup = Number(state.data?.stats?.srs_warmup_due || 0);
    const allowWarmup = state.data?.settings?.startup_srs_warmup !== "false";
    let alreadyDismissed = false;
    try { alreadyDismissed = sessionStorage.getItem("pavlingo_warmup_dismissed") === "1"; } catch (_) {}
    if (dueWarmup > 0 && allowWarmup && !alreadyDismissed) {
      setTimeout(() => {
        openSrsWarmupModal({
          lang: state.language,
          settings: state.data?.settings || {},
          includeRecent: false,
          limit: 7,
          onComplete: () => refresh(),
          toast,
        }).catch(() => {});
      }, 350);
    }
  } catch (err) {
    document.getElementById("view-root").innerHTML = `
      <div class="card empty-card">
        <h2>Не удалось подключиться к серверу</h2>
        <p>${err.message}</p>
      </div>`;
  }
}

init();
