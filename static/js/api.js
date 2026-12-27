import { localEngine } from "./local_engine.js";

// Auto-detects whether Python backend (/api/health) is running, or falls back seamlessly
// to 100% browser-native localEngine (GitHub Pages / standalone iPhone PWA mode).
let modePromise = null;

async function isStaticMode() {
  if (modePromise) return modePromise;
  modePromise = (async () => {
    if (window.location.hostname.endsWith("github.io") || window.location.protocol === "file:") {
      return true;
    }
    try {
      const res = await fetch("./api/health", { cache: "no-store" });
      if (!res.ok) return true;
      const data = await res.json();
      return !data.ok;
    } catch (_) {
      return true;
    }
  })();
  return modePromise;
}

async function request(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  return data;
}

export const api = {
  isStaticMode,
  health: async () => ((await isStaticMode()) ? localEngine.health() : request("./api/health")),
  bootstrap: async (lang) => ((await isStaticMode()) ? localEngine.bootstrap(lang) : request(`./api/bootstrap?lang=${encodeURIComponent(lang)}`)),
  getWidgetPayload: async (lang) => ((await isStaticMode()) ? localEngine.getWidgetPayload(lang) : request(`./api/widget?lang=${encodeURIComponent(lang)}`)),
  getDailyQuest: async ({ lang, count = 30 }) =>
    (await isStaticMode())
      ? localEngine.getDailyQuest({ lang, count })
      : request(`./api/daily/quest?lang=${encodeURIComponent(lang)}&count=${encodeURIComponent(count)}`),
  getSettings: async () => ((await isStaticMode()) ? localEngine.getSettings() : request("./api/settings")),
  saveSettings: async (updates) => ((await isStaticMode()) ? localEngine.saveSettings(updates) : request("./api/settings", { method: "POST", body: JSON.stringify(updates) })),
  testAI: async (cfg) => ((await isStaticMode()) ? localEngine.testAI(cfg) : request("./api/ai/test", { method: "POST", body: JSON.stringify(cfg) })),

  getTopics: async (lang, track = "all") => ((await isStaticMode()) ? localEngine.getTopics(lang, track) : request(`./api/topics?lang=${encodeURIComponent(lang)}&track=${encodeURIComponent(track)}`)),
  getTopicDetail: async (id) => ((await isStaticMode()) ? localEngine.getTopicDetail(id) : request(`./api/topics/${encodeURIComponent(id)}`)),
  deleteTopic: async (id) => ((await isStaticMode()) ? localEngine.deleteTopic(id) : request(`./api/topics/${encodeURIComponent(id)}`, { method: "DELETE" })),
  extractPdf: async (payload) => ((await isStaticMode()) ? localEngine.extractPdf(payload) : request("./api/pdf/extract", { method: "POST", body: JSON.stringify(payload) })),
  importNotes: async (payload) => ((await isStaticMode()) ? localEngine.importNotes(payload) : request("./api/topics/import-notes", { method: "POST", body: JSON.stringify(payload) })),

  getPracticeQueue: async (opts) => {
    if (await isStaticMode()) return localEngine.getPracticeQueue(opts);
    const p = new URLSearchParams({ lang: opts.lang, mode: opts.mode || "topic", limit: String(opts.limit || 10) });
    if (opts.topicId) p.set("topic_id", opts.topicId);
    if (opts.practiceMode) p.set("practice_mode", opts.practiceMode);
    if (opts.exclude?.length) p.set("exclude", opts.exclude.join(","));
    return request(`./api/practice/queue?${p.toString()}`);
  },
  generateMoreExercises: async (payload) => ((await isStaticMode()) ? localEngine.generateMoreExercises(payload) : request("./api/practice/generate", { method: "POST", body: JSON.stringify(payload) })),
  checkAnswer: async (payload) => ((await isStaticMode()) ? localEngine.checkAnswer(payload) : request("./api/practice/check", { method: "POST", body: JSON.stringify(payload) })),
  logActivity: async (payload) => ((await isStaticMode()) ? localEngine.logActivity(payload) : request("./api/activity/log", { method: "POST", body: JSON.stringify(payload) })),

  getVocab: async (opts) => {
    if (await isStaticMode()) return localEngine.getVocab(opts);
    const p = new URLSearchParams({ lang: opts.lang, filter: opts.filter || "all" });
    if (opts.tag) p.set("tag", opts.tag);
    if (opts.q) p.set("q", opts.q);
    return request(`./api/vocab?${p.toString()}`);
  },
  getSrsWarmup: async ({ lang, limit = 7, includeRecent = false }) => {
    if (await isStaticMode()) return localEngine.getSrsWarmup({ lang, limit, includeRecent });
    return request(`./api/srs/warmup?lang=${encodeURIComponent(lang)}&limit=${encodeURIComponent(limit)}&include_recent=${includeRecent ? "1" : "0"}`);
  },
  reviewSrsItem: async (payload) =>
    (await isStaticMode())
      ? localEngine.reviewSrsItem(payload)
      : request("./api/srs/review-item", { method: "POST", body: JSON.stringify(payload) }),
  addVocab: async (payload) => ((await isStaticMode()) ? localEngine.addVocab(payload) : request("./api/vocab", { method: "POST", body: JSON.stringify(payload) })),
  generateVocab: async (payload) => ((await isStaticMode()) ? localEngine.generateVocab(payload) : request("./api/vocab/generate", { method: "POST", body: JSON.stringify(payload) })),
  deleteVocab: async (id) => ((await isStaticMode()) ? localEngine.deleteVocab(id) : request(`./api/vocab/${id}`, { method: "DELETE" })),
  reviewVocab: async (id, quality) => ((await isStaticMode()) ? localEngine.reviewVocab(id, quality) : request(`./api/vocab/${id}/review`, { method: "POST", body: JSON.stringify({ quality }) })),

  getErrors: async (lang, status = "active") => ((await isStaticMode()) ? localEngine.getErrors(lang, status) : request(`./api/errors?lang=${encodeURIComponent(lang)}&status=${encodeURIComponent(status)}`)),
  rehabError: async (id, payload) => ((await isStaticMode()) ? localEngine.rehabError(id, payload) : request(`./api/errors/${id}/rehab`, { method: "POST", body: JSON.stringify(payload) })),
  deleteError: async (id) => ((await isStaticMode()) ? localEngine.deleteError(id) : request(`./api/errors/${id}`, { method: "DELETE" })),

  createChatSession: async (payload) => ((await isStaticMode()) ? localEngine.createChatSession(payload) : request("./api/chat/sessions", { method: "POST", body: JSON.stringify(payload) })),
  sendChatMessage: async (id, content) => ((await isStaticMode()) ? localEngine.sendChatMessage(id, content) : request(`./api/chat/sessions/${id}/message`, { method: "POST", body: JSON.stringify({ content }) })),

  exportBackup: async () => ((await isStaticMode()) ? localEngine.exportBackup() : request("./api/export")),
  importBackup: async (payload) => ((await isStaticMode()) ? localEngine.importBackup(payload) : request("./api/import-backup", { method: "POST", body: JSON.stringify(payload) })),

  getWritingTasks: async (lang) => ((await isStaticMode()) ? localEngine.getWritingTasks(lang) : request(`./api/writing/tasks?lang=${encodeURIComponent(lang)}`)),
  evaluateWriting: async (payload) => ((await isStaticMode()) ? localEngine.evaluateWriting(payload) : request("./api/writing/evaluate", { method: "POST", body: JSON.stringify(payload) })),
  deleteWritingSubmission: async (id) => ((await isStaticMode()) ? localEngine.deleteWritingSubmission(id) : request(`./api/writing/submissions/${id}`, { method: "DELETE" })),
};
