import { api } from "./api.js";

/**
 * Updates iOS/macOS PWA Home Screen App Icon Badge (when supported).
 */
export function updateAppBadge(goalProgress) {
  if (!goalProgress || typeof navigator === "undefined") return;
  try {
    if (goalProgress.daily_completed) {
      if (typeof navigator.clearAppBadge === "function") navigator.clearAppBadge().catch(() => {});
    } else if (typeof navigator.setAppBadge === "function") {
      navigator.setAppBadge(goalProgress.daily_remaining || 1).catch(() => {});
    }
  } catch (_) {}
}

let lastGistSyncAt = 0;

/**
 * Syncs compact widget stats to a Secret GitHub Gist (optional, 100% free).
 * Enables automatic 24/7 iPhone Home Screen widget updates + Mac <-> iPhone sync.
 */
export async function syncWidgetToGist(lang = "en", { force = false, includeBackup = false } = {}) {
  const now = Date.now();
  if (!force && now - lastGistSyncAt < 8000) return { skipped: true };

  const settings = await api.getSettings();
  const token = (settings.widget_gist_token || "").trim();
  if (!token) return { ok: false, reason: "no_token" };

  lastGistSyncAt = now;
  const payload = await api.getWidgetPayload(lang);
  const files = {
    "pavlingo_widget.json": { content: JSON.stringify(payload, null, 2) },
  };
  if (includeBackup) {
    const backup = await api.exportBackup();
    files["pavlingo_backup.json"] = { content: JSON.stringify(backup) };
  }

  const gistId = (settings.widget_gist_id || "").trim();
  const headers = {
    Accept: "application/vnd.github+json",
    Authorization: `Bearer ${token}`,
    "Content-Type": "application/json",
  };

  let res;
  if (gistId) {
    res = await fetch(`https://api.github.com/gists/${encodeURIComponent(gistId)}`, {
      method: "PATCH",
      headers,
      body: JSON.stringify({ files }),
    });
  } else {
    res = await fetch("https://api.github.com/gists", {
      method: "POST",
      headers,
      body: JSON.stringify({
        description: `${payload.brand || "Pavlingo"} — iPhone Widget & Sync`,
        public: false,
        files,
      }),
    });
  }

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.message || `GitHub Gist HTTP ${res.status}`);
  }
  if (data.id && data.id !== gistId) {
    await api.saveSettings({ widget_gist_id: data.id });
  }
  return { ok: true, gist_id: data.id || gistId, raw_url: data.files?.["pavlingo_widget.json"]?.raw_url || "" };
}

/**
 * Pulls full progress backup from Secret GitHub Gist (Mac <-> iPhone sync).
 */
export async function pullBackupFromGist() {
  const settings = await api.getSettings();
  const token = (settings.widget_gist_token || "").trim();
  const gistId = (settings.widget_gist_id || "").trim();
  if (!token || !gistId) throw new Error("Укажите GitHub Token и Gist ID");

  const res = await fetch(`https://api.github.com/gists/${encodeURIComponent(gistId)}`, {
    headers: { Accept: "application/vnd.github+json", Authorization: `Bearer ${token}` },
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.message || `GitHub Gist HTTP ${res.status}`);
  const raw = data.files?.["pavlingo_backup.json"]?.content;
  if (!raw) throw new Error("В этом Gist ещё нет бэкапа — сначала нажмите «Отправить в облако» на другом устройстве.");
  const backup = JSON.parse(raw);
  await api.importBackup(backup);
  return { ok: true, exported_at: backup.exported_at };
}

/**
 * Builds a 1-tap Scriptable URL scheme link to push current stats straight into iPhone widget (zero tokens required).
 */
export function buildScriptableSyncUrl(widgetPayload) {
  const compact = {
    b: widgetPayload.brand,
    d: widgetPayload.date,
    s: widgetPayload.streak,
    dn: widgetPayload.daily_done,
    dt: widgetPayload.daily_target,
    g: widgetPayload.goal_title,
    p: widgetPayload.overall_pct,
    hl: widgetPayload.hours_left,
    wl: widgetPayload.words_left,
    tl: widgetPayload.topics_left,
    dl: widgetPayload.drills_left,
    xp: widgetPayload.today_xp,
    dd: widgetPayload.days_to_deadline,
  };
  const json = JSON.stringify(compact);
  return `scriptable:///run/PavlingoWidget?data=${encodeURIComponent(json)}`;
}

/**
 * Generates the ready-to-paste native iOS Scriptable Widget JS code.
 */
export function generateScriptableCode({
  gistId = "",
  gistToken = "",
  localApiUrl = "",
  appUrl = "https://pavelsadovskii.github.io/pavlingo/",
  brandName = "Pavlingo",
  samplePayload = null,
}) {
  const fallbackObj = samplePayload || {
    brand: brandName,
    date: new Date().toISOString().slice(0, 10),
    streak: 0,
    daily_done: 0,
    daily_target: 30,
    goal_title: "Уверенный C1 для JKU AI",
    overall_pct: 0,
    hours_left: 120,
    words_left: 1000,
    topics_left: 14,
    drills_left: 1500,
    today_xp: 0,
    days_to_deadline: null,
  };

  return `// ============================================================
// ${brandName} — Native iOS Home Screen & Lock Screen Widget
// Установка: скачайте бесплатное приложение Scriptable (App Store),
// создайте скрипт с именем "PavlingoWidget" и вставьте этот код.
// ============================================================

const GIST_ID = ${JSON.stringify(gistId || "")};
const GIST_TOKEN = ${JSON.stringify(gistToken || "")};
const LOCAL_URL = ${JSON.stringify(localApiUrl || "")};
const APP_URL = ${JSON.stringify(appUrl)};

const fm = FileManager.iCloud();
const cachePath = fm.joinPath(fm.documentsDirectory(), "pavlingo_widget_cache.json");

function todayISO() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
}

function expandCompact(c) {
  if (!c || c.daily_target !== undefined) return c;
  return {
    brand: c.b || ${JSON.stringify(brandName)},
    date: c.d || todayISO(),
    streak: Number(c.s || 0),
    daily_done: Number(c.dn || 0),
    daily_target: Number(c.dt || 30),
    goal_title: c.g || "Моя цель",
    overall_pct: Number(c.p || 0),
    hours_left: Number(c.hl ?? 120),
    words_left: Number(c.wl ?? 1000),
    topics_left: Number(c.tl ?? 14),
    drills_left: Number(c.dl ?? 1500),
    today_xp: Number(c.xp || 0),
    days_to_deadline: c.dd ?? null,
  };
}

async function loadStats() {
  // 1. Instant 1-tap update via URL scheme from Pavlingo PWA
  if (args.queryParameters && args.queryParameters.data) {
    try {
      const parsed = expandCompact(JSON.parse(args.queryParameters.data));
      fm.writeString(cachePath, JSON.stringify(parsed));
      return { data: parsed, fromUrl: true };
    } catch (e) {}
  }

  // 2. Automatic cloud sync via Secret GitHub Gist
  if (GIST_ID && GIST_TOKEN) {
    try {
      const req = new Request("https://api.github.com/gists/" + GIST_ID);
      req.headers = { Authorization: "Bearer " + GIST_TOKEN, Accept: "application/vnd.github+json" };
      const gist = await req.loadJSON();
      const raw = gist?.files?.["pavlingo_widget.json"]?.content;
      if (raw) {
        const parsed = JSON.parse(raw);
        fm.writeString(cachePath, JSON.stringify(parsed));
        return { data: parsed, fromUrl: false };
      }
    } catch (e) {}
  }

  // 3. Optional local Mac server over Wi-Fi
  if (LOCAL_URL) {
    try {
      const req = new Request(LOCAL_URL);
      req.timeoutInterval = 3;
      const parsed = await req.loadJSON();
      if (parsed && parsed.daily_target) {
        fm.writeString(cachePath, JSON.stringify(parsed));
        return { data: parsed, fromUrl: false };
      }
    } catch (e) {}
  }

  // 4. Offline iCloud cache fallback
  if (fm.fileExists(cachePath)) {
    try {
      await fm.downloadFileFromiCloud(cachePath);
      return { data: JSON.parse(fm.readString(cachePath)), fromUrl: false };
    } catch (e) {}
  }

  return { data: ${JSON.stringify(fallbackObj)}, fromUrl: false };
}

const { data: raw, fromUrl } = await loadStats();
const today = todayISO();
const isToday = raw.date === today;
const dailyDone = isToday ? Number(raw.daily_done || 0) : 0;
const dailyTarget = Math.max(1, Number(raw.daily_target || 30));
const dailyCompleted = dailyDone >= dailyTarget;
const practicedToday = dailyDone > 0;
const remaining = Math.max(0, dailyTarget - dailyDone);
const streak = Number(raw.streak || 0);

// Duolingo-inspired dynamic color mood!
const bgGrad = new LinearGradient();
bgGrad.locations = [0, 1];
if (dailyCompleted) {
  bgGrad.colors = [new Color("#0B2A1E"), new Color("#134E3A")]; // Calm Emerald Done
} else if (practicedToday) {
  bgGrad.colors = [new Color("#102040"), new Color("#1E3A8A")]; // Active Blue In-Progress
} else {
  bgGrad.colors = [new Color("#2A1215"), new Color("#7C2D12")]; // Urgent Duolingo Reminder
}

const w = new ListWidget();
w.url = APP_URL;
w.backgroundGradient = bgGrad;
w.setPadding(14, 15, 14, 15);
w.refreshAfterDate = new Date(Date.now() + 15 * 60 * 1000);

const fam = config.widgetFamily || "medium";

if (fam === "accessoryRectangular") {
  // iPhone Lock Screen Widget
  const l1 = w.addText((dailyCompleted ? "✅ " : "🔥 ") + (raw.brand || "${brandName}") + " • " + streak + " дн.");
  l1.font = Font.boldSystemFont(13);
  const l2 = w.addText(dailyCompleted ? "Дневной план выполнен!" : "Сегодня: " + dailyDone + "/" + dailyTarget + " (ост. " + remaining + ")");
  l2.font = Font.systemFont(12);
  const l3 = w.addText("До цели: " + raw.hours_left + " ч • " + raw.words_left + " слов");
  l3.font = Font.systemFont(11);
} else {
  // Top row: Brand + Streak
  const top = w.addStack();
  top.centerAlignContent();
  const brandTxt = top.addText(raw.brand || "${brandName}");
  brandTxt.font = Font.boldSystemFont(13);
  brandTxt.textColor = new Color("#FFFFFF", 0.85);
  top.addSpacer();

  const streakTxt = top.addText("🔥 " + streak + " дн.");
  streakTxt.font = Font.boldSystemFont(13);
  streakTxt.textColor = new Color("#FDE047");

  w.addSpacer(6);

  // Main Duolingo-style Status Headline
  const statusStr = dailyCompleted
    ? "✅ Цель на сегодня выполнена!"
    : practicedToday
    ? "⚡ В процессе: " + dailyDone + " / " + dailyTarget
    : "⏰ Ещё не занимался сегодня!";
  const statusEl = w.addText(statusStr);
  statusEl.font = Font.boldSystemFont(fam === "small" ? 14 : 16);
  statusEl.textColor = Color.white();
  statusEl.minimumScaleFactor = 0.75;

  w.addSpacer(4);

  // Sub-line: remaining tasks today
  const subStr = dailyCompleted
    ? "Страйк защищён • Можно ещё попрактиковаться"
    : "Осталось заданий сегодня: " + remaining + " из " + dailyTarget;
  const subEl = w.addText(subStr);
  subEl.font = Font.mediumSystemFont(11.5);
  subEl.textColor = new Color("#FFFFFF", 0.78);

  w.addSpacer(8);

  // Visual progress bar (today's quest)
  const barW = fam === "small" ? 128 : 290;
  const ctx = new DrawContext();
  ctx.size = new Size(barW, 8);
  ctx.opaque = false;
  ctx.respectScreenScale = true;
  ctx.setFillColor(new Color("#FFFFFF", 0.22));
  const bgPath = new Path();
  bgPath.addRoundedRect(new Rect(0, 0, barW, 8), 4, 4);
  ctx.addPath(bgPath);
  ctx.fillPath();
  const pct = Math.min(1, dailyDone / dailyTarget);
  if (pct > 0) {
    ctx.setFillColor(dailyCompleted ? new Color("#34D399") : new Color("#38BDF8"));
    const fgPath = new Path();
    fgPath.addRoundedRect(new Rect(0, 0, Math.max(8, barW * pct), 8), 4, 4);
    ctx.addPath(fgPath);
    ctx.fillPath();
  }
  const barImg = w.addImage(ctx.getImage());
  barImg.imageSize = new Size(barW, 8);

  w.addSpacer(8);

  // Goal countdown footer
  const goalTitle = w.addText("🎯 " + (raw.goal_title || "Моя цель") + " (" + (raw.overall_pct || 0) + "%)");
  goalTitle.font = Font.semiboldSystemFont(11.5);
  goalTitle.textColor = new Color("#FFFFFF", 0.92);
  goalTitle.lineLimit = 1;

  w.addSpacer(3);

  const leftLine = fam === "small"
    ? "⏳ " + raw.hours_left + " ч • " + raw.words_left + " сл."
    : "⏳ Осталось: " + raw.hours_left + " ч • " + raw.words_left + " слов • " + raw.topics_left + " тем • " + raw.drills_left + " фраз";
  const leftEl = w.addText(leftLine);
  leftEl.font = Font.mediumSystemFont(11);
  leftEl.textColor = new Color("#FFFFFF", 0.75);
  leftEl.lineLimit = 1;
}

if (config.runsInWidget) {
  Script.setWidget(w);
} else {
  await w.presentMedium();
  if (fromUrl) Safari.open(APP_URL);
}
Script.complete();
`;
}
