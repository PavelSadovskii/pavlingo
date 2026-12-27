import { api } from "./api.js";

/**
 * Updates iOS/macOS PWA Home Screen App Icon Badge (when supported).
 */
export function updateAppBadge(goalProgress) {
  if (!goalProgress || typeof navigator === "undefined") return;
  try {
    if (goalProgress.daily_completed || goalProgress.day_credited) {
      if (typeof navigator.clearAppBadge === "function") navigator.clearAppBadge().catch(() => {});
    } else if (typeof navigator.setAppBadge === "function") {
      navigator.setAppBadge(goalProgress.daily_remaining || 1).catch(() => {});
    }
  } catch (_) {}
}

function localISO(d = new Date()) {
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}

function diffCalendarDays(fromISO, toISO) {
  if (!fromISO || !toISO) return 999;
  const a = new Date(`${fromISO}T00:00:00`);
  const b = new Date(`${toISO}T00:00:00`);
  if (Number.isNaN(a.getTime()) || Number.isNaN(b.getTime())) return 999;
  return Math.round((b - a) / 86400000);
}

/**
 * Shared dynamic Duolingo-style message & mood engine (used in Settings Preview + mirrors Scriptable).
 */
export function computeWidgetPresentation(raw, { now = new Date(), forcedMood = "", slotOffset = 0 } = {}) {
  const today = localISO(now);
  const name = (raw.user_name || "Павел").trim() || "Павел";
  const lastActive = raw.last_active_date || (raw.practiced_today ? raw.date : "");
  const daysSince = lastActive ? diffCalendarDays(lastActive, today) : -1;

  // Strict 1-missed-day streak reset:
  // daysSince === 0 -> practiced today (streak alive)
  // daysSince === 1 -> practiced yesterday, today still open until midnight (streak alive)
  // daysSince >= 2  -> missed at least 1 full calendar day -> streak IMMEDIATELY resets to 0!
  let streak = Number(raw.streak || 0);
  let streakLost = false;
  let missedDays = 0;
  if (daysSince >= 2) {
    streak = 0;
    streakLost = true;
    missedDays = daysSince - 1;
  } else if (daysSince < 0) {
    streak = 0;
  }

  const isToday = raw.date === today;
  const dailyDone = isToday ? Number(raw.daily_done || 0) : 0;
  const dailyTarget = Math.max(1, Number(raw.daily_target || 30));
  const dailyMinCredit = Math.min(dailyTarget, Math.max(1, Number(raw.daily_min_credit || 15)));
  const dayCredited = dailyDone >= dailyMinCredit;
  const remaining = Math.max(0, dailyTarget - dailyDone);
  const dailyPct = Math.min(100, Math.round((dailyDone / dailyTarget) * 100));

  const hour = now.getHours();
  const minsToMidnight = 24 * 60 - (hour * 60 + now.getMinutes());
  const hoursToMidnight = Math.max(1, Math.ceil(minsToMidnight / 60));

  const hoursLeft = raw.hours_left ?? 60;
  const wordsLeft = raw.words_left ?? 540;
  const topicsLeft = raw.topics_left ?? 22;
  const drillsLeft = raw.drills_left ?? 1000;

  let mood = forcedMood;
  if (!mood) {
    if (dailyDone >= dailyTarget || dayCredited) mood = "done";
    else if (dailyDone > 0) mood = "working";
    else if (streakLost) mood = "sad";
    else if (hour >= 19) mood = "urgent";
    else mood = "judging";
  }

  if (forcedMood === "sad") {
    streak = 0;
    missedDays = Math.max(1, missedDays || 1);
  }
  const displayDone = forcedMood === "done" ? dailyTarget : forcedMood === "working" ? Math.max(1, Math.round(dailyTarget * 0.45)) : forcedMood ? 0 : dailyDone;
  const displayRemaining = Math.max(0, dailyTarget - displayDone);
  const displayPct = Math.min(100, Math.round((displayDone / dailyTarget) * 100));
  const displayHoursToMidnight = forcedMood === "urgent" ? Math.min(5, Math.max(1, hoursToMidnight > 5 ? 4 : hoursToMidnight)) : hoursToMidnight;
  const displayStreak = forcedMood === "done" ? Math.max(1, streak || 5) : forcedMood === "urgent" ? Math.max(1, streak || 4) : streak;

  const pools = {
    judging: [
      `${name}, пройдите урок — это всего 10–15 минут!`,
      `${name}, а как вы хотите найти работу на английском, если вы его не учите?`,
      `${name}, ваш прогресс стоит на месте, а вам нужно ещё ${hoursLeft} ч!`,
      `${name}, ${wordsLeft} слов и коллокаций сами себя не выучат!`,
      `${name}, сегодня всё ещё 0/${dailyTarget} — не откладывайте на вечер!`,
      `${name}, пара фраз сейчас — и уверенный C1 на шаг ближе.`,
      `${name}, интервью и лекции на английском не ждут — начнём?`,
    ],
    urgent: [
      `${name}, осталось меньше ${displayHoursToMidnight} ч, чтобы успеть сегодня!`,
      `${name}, до полуночи ${displayHoursToMidnight} ч — ${displayStreak > 0 ? `страйк ${displayStreak} дн. сгорит в 00:00!` : "успейте закрыть день!"}`,
      `${name}, а как вы хотите найти работу на английском, если сегодня 0 уроков?`,
      `${name}, последний шанс на сегодня — меньше ${displayHoursToMidnight} ч до 00:00!`,
      `${name}, ваш прогресс стоит на месте — успейте сделать урок до полуночи!`,
    ],
    sad: [
      `${name}, вы пропустили день — счётчик обнулился (0 дн.). Пора вернуться!`,
      `${name}, ваш прогресс стоит на месте, а вам нужно ещё ${hoursLeft} ч до цели!`,
      `${name}, а как вы хотите найти работу на английском, если пропускаете дни?`,
      `${name}, страйк погас… 10 минут сегодня — и начнём новую серию!`,
      `${name}, ${wordsLeft} слов всё ещё ждут вас — не бросайте цель!`,
    ],
    working: [
      `${name}, отличный старт! Осталось ещё ${displayRemaining} из ${dailyTarget}.`,
      `${name}, вы в потоке — добьём оставшиеся ${displayRemaining} заданий?`,
      `${name}, ещё немного! ${displayRemaining} заданий и день закрыт.`,
    ],
    done: [
      `${name}, красавчик! План дня закрыт, страйк ${displayStreak} дн. защищён!`,
      `${name}, отличная работа! До цели осталось ${hoursLeft} ч и ${wordsLeft} слов.`,
      `${name}, сегодня вы стали ближе к работе мечты на английском!`,
      `${name}, день засчитан! Можно отдыхать или сделать бонус-раунд.`,
    ],
  };

  const dayOfYear = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000);
  const slot = Math.abs(dayOfYear * 7 + Math.floor(hour / 2) + Number(slotOffset || 0));
  const list = pools[mood] || pools.judging;
  const headline = list[slot % list.length];

  const artMap = {
    done: "art_done.jpg",
    working: "art_working.jpg",
    judging: "art_day.jpg",
    urgent: "art_urgent.jpg",
    sad: "art_reset.jpg",
  };

  const subLine =
    mood === "done"
      ? `Сегодня: ${displayDone}/${dailyTarget} • Страйк защищён`
      : mood === "working"
      ? `Выполнено ${displayDone} из ${dailyTarget} • Осталось ${displayRemaining}`
      : mood === "sad"
      ? `Страйк обнулён (0 дн.) • Сегодня: 0/${dailyTarget}`
      : mood === "urgent"
      ? `До 00:00 < ${displayHoursToMidnight} ч • Осталось ${displayRemaining} из ${dailyTarget}`
      : `Сегодня: ${displayDone}/${dailyTarget} • Осталось ${displayRemaining}`;

  return {
    mood,
    headline,
    subLine,
    artFile: artMap[mood] || "mascot_judging.jpg",
    streak: displayStreak,
    dailyDone: displayDone,
    dailyTarget,
    dailyPct: displayPct,
    hoursLeft,
    wordsLeft,
    topicsLeft,
    drillsLeft,
    goalTitle: raw.goal_title || "Моя цель",
    overallPct: raw.overall_pct || 0,
  };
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
    n: widgetPayload.user_name || "Павел",
    d: widgetPayload.date,
    la: widgetPayload.last_active_date || "",
    s: widgetPayload.streak,
    dn: widgetPayload.daily_done,
    dt: widgetPayload.daily_target,
    dm: widgetPayload.daily_min_credit || 15,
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
 * Generates the ready-to-paste native iOS Scriptable Widget JS code
 * with dynamic rotating phrases, optional Apple-style 3D status icons,
 * and strict 1-day-missed streak reset.
 */
export function generateScriptableCode({
  gistId = "",
  gistToken = "",
  localApiUrl = "",
  appUrl = "https://pavelsadovskii.github.io/pavlingo/",
  brandName = "Pavlingo",
  userName = "Павел",
  noSafariOnTap = true,
  showArt = true,
  samplePayload = null,
}) {
  const cleanAppBase = (appUrl || "https://pavelsadovskii.github.io/pavlingo/").replace(/\/?$/, "/");
  const artBaseUrl = `${cleanAppBase}widget-art/`;
  const fallbackObj = samplePayload || {
    brand: brandName,
    user_name: userName,
    date: localISO(new Date()),
    last_active_date: "",
    streak: 0,
    daily_done: 0,
    daily_target: 30,
    goal_title: "Пройти весь учебник (A1 → C1+ & JKU AI)",
    overall_pct: 0,
    hours_left: 60,
    words_left: 540,
    topics_left: 22,
    drills_left: 1000,
    today_xp: 0,
    days_to_deadline: null,
  };

  return `// ============================================================
// ${brandName} v2 — Dynamic iOS Home Screen & Lock Screen Widget
// • Меняет фразы по времени суток и дням
// • 5 минималистичных 3D-иконок статуса (можно отключить в Настройках)
// • Строго обнуляет счётчик дней (0 дн.), если пропущен 1 полный день
// ============================================================

const GIST_ID = ${JSON.stringify(gistId || "")};
const GIST_TOKEN = ${JSON.stringify(gistToken || "")};
const LOCAL_URL = ${JSON.stringify(localApiUrl || "")};
const APP_URL = ${JSON.stringify(cleanAppBase)};
const ART_BASE = ${JSON.stringify(artBaseUrl)};
const DEFAULT_NAME = ${JSON.stringify(userName || "Павел")};
const OPEN_SAFARI_ON_TAP = ${noSafariOnTap ? "false" : "true"};
const SHOW_ART = ${showArt ? "true" : "false"};

const fm = FileManager.iCloud();
const docsDir = fm.documentsDirectory();
const cachePath = fm.joinPath(docsDir, "pavlingo_widget_cache.json");

function todayISO(d = new Date()) {
  const pad = (n) => String(n).padStart(2, "0");
  return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
}

function diffDays(fromISO, toISO) {
  if (!fromISO || !toISO) return -1;
  const a = new Date(fromISO + "T00:00:00");
  const b = new Date(toISO + "T00:00:00");
  if (isNaN(a.getTime()) || isNaN(b.getTime())) return -1;
  return Math.round((b - a) / 86400000);
}

function expandCompact(c) {
  if (!c || c.daily_target !== undefined) return c;
  return {
    brand: c.b || ${JSON.stringify(brandName)},
    user_name: c.n || DEFAULT_NAME,
    date: c.d || todayISO(),
    last_active_date: c.la || (Number(c.dn || 0) > 0 ? c.d : ""),
    streak: Number(c.s || 0),
    daily_done: Number(c.dn || 0),
    daily_target: Number(c.dt || 30),
    daily_min_credit: Number(c.dm || 15),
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
  if (args.queryParameters && args.queryParameters.data) {
    try {
      const parsed = expandCompact(JSON.parse(args.queryParameters.data));
      fm.writeString(cachePath, JSON.stringify(parsed));
      return { data: parsed, fromUrl: true };
    } catch (e) {}
  }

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

  if (fm.fileExists(cachePath)) {
    try {
      await fm.downloadFileFromiCloud(cachePath);
      return { data: JSON.parse(fm.readString(cachePath)), fromUrl: false };
    } catch (e) {}
  }

  return { data: ${JSON.stringify(fallbackObj)}, fromUrl: false };
}

async function loadMascotImage(fileName) {
  const localPath = fm.joinPath(docsDir, "pavlingo_" + fileName);
  if (fm.fileExists(localPath)) {
    try {
      await fm.downloadFileFromiCloud(localPath);
      const img = fm.readImage(localPath);
      if (img) return img;
    } catch (e) {}
  }
  try {
    const req = new Request(ART_BASE + fileName);
    req.timeoutInterval = 5;
    const img = await req.loadImage();
    if (img) {
      fm.writeImage(localPath, img);
      return img;
    }
  } catch (e) {}
  return null;
}

const { data: raw, fromUrl } = await loadStats();
const now = new Date();
const today = todayISO(now);
const name = (raw.user_name || DEFAULT_NAME || "Павел").trim();
const isToday = raw.date === today;
const dailyDone = isToday ? Number(raw.daily_done || 0) : 0;
const dailyTarget = Math.max(1, Number(raw.daily_target || 30));
const dailyMinCredit = Math.min(dailyTarget, Math.max(1, Number(raw.daily_min_credit || 15)));
const dayCredited = dailyDone >= dailyMinCredit;
const remaining = Math.max(0, dailyTarget - dailyDone);

// Strict 1-missed-day streak reset directly on iPhone!
const lastActive = raw.last_active_date || (Number(raw.daily_done || 0) > 0 ? raw.date : "");
const daysSince = diffDays(lastActive, today);
let streak = Number(raw.streak || 0);
let streakLost = false;
let missedDays = 0;
if (daysSince >= 2) {
  streak = 0;
  streakLost = true;
  missedDays = daysSince - 1;
} else if (daysSince < 0) {
  streak = 0;
}

const hour = now.getHours();
const minsLeft = 24 * 60 - (hour * 60 + now.getMinutes());
const hoursToMidnight = Math.max(1, Math.ceil(minsLeft / 60));
const hoursLeft = raw.hours_left ?? 120;
const wordsLeft = raw.words_left ?? 1000;
const topicsLeft = raw.topics_left ?? 14;

let mood = "judging";
if (dailyDone >= dailyTarget || dayCredited) mood = "done";
else if (dailyDone > 0) mood = "working";
else if (streakLost) mood = "sad";
else if (hour >= 19) mood = "urgent";

const POOLS = {
  judging: [
    name + ", пройдите урок — это всего 10–15 минут!",
    name + ", а как вы хотите найти работу на английском, если вы его не учите?",
    name + ", ваш прогресс стоит на месте, а вам нужно ещё " + hoursLeft + " ч!",
    name + ", " + wordsLeft + " слов и коллокаций сами себя не выучат!",
    name + ", сегодня всё ещё 0/" + dailyTarget + " — не откладывайте на вечер!",
    name + ", пара фраз сейчас — и уверенный C1 на шаг ближе.",
    name + ", интервью и лекции на английском не ждут — начнём?",
  ],
  urgent: [
    name + ", осталось меньше " + hoursToMidnight + " ч, чтобы успеть сегодня!",
    name + ", до полуночи " + hoursToMidnight + " ч — " + (streak > 0 ? "страйк " + streak + " дн. сгорит в 00:00!" : "успейте закрыть день!"),
    name + ", а как вы хотите найти работу на английском, если сегодня 0 уроков?",
    name + ", последний шанс на сегодня — меньше " + hoursToMidnight + " ч до 00:00!",
    name + ", ваш прогресс стоит на месте — успейте сделать урок до полуночи!",
  ],
  sad: [
    name + ", вы пропустили день — счётчик обнулился (0 дн.). Пора вернуться!",
    name + ", ваш прогресс стоит на месте, а вам нужно ещё " + hoursLeft + " ч до цели!",
    name + ", а как вы хотите найти работу на английском, если пропускаете дни?",
    name + ", страйк погас… 10 минут сегодня — и начнём новую серию!",
    name + ", " + wordsLeft + " слов всё ещё ждут вас — не бросайте цель!",
  ],
  working: [
    name + ", отличный старт! Осталось ещё " + remaining + " из " + dailyTarget + ".",
    name + ", вы в потоке — добьём оставшиеся " + remaining + " заданий?",
    name + ", ещё немного! " + remaining + " заданий и день закрыт.",
  ],
  done: [
    name + ", красавчик! План дня закрыт, страйк " + streak + " дн. защищён!",
    name + ", отличная работа! До цели осталось " + hoursLeft + " ч и " + wordsLeft + " слов.",
    name + ", сегодня вы стали ближе к работе мечты на английском!",
    name + ", день засчитан! Можно отдыхать или сделать бонус-раунд.",
  ],
};

const dayOfYear = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000);
const slot = dayOfYear * 7 + Math.floor(hour / 2);
const msgList = POOLS[mood] || POOLS.judging;
const headline = msgList[slot % msgList.length];

const ART_FILES = {
  done: "art_done.jpg",
  working: "art_working.jpg",
  judging: "art_day.jpg",
  urgent: "art_urgent.jpg",
  sad: "art_reset.jpg",
};
const GRADIENTS = {
  done: ["#0B2A1E", "#134E3A"],
  working: ["#142854", "#1E3A8A"],
  judging: ["#4A1D12", "#9A3412"],
  urgent: ["#5C1218", "#991B1B"],
  sad: ["#1F2437", "#334155"],
};

const statusArtImg = SHOW_ART ? await loadMascotImage(ART_FILES[mood]) : null;

const bgGrad = new LinearGradient();
bgGrad.locations = [0, 1];
bgGrad.colors = [new Color(GRADIENTS[mood][0]), new Color(GRADIENTS[mood][1])];

const w = new ListWidget();
if (OPEN_SAFARI_ON_TAP) w.url = APP_URL;
w.backgroundGradient = bgGrad;
w.setPadding(12, 14, 12, 14);
w.refreshAfterDate = new Date(Date.now() + 30 * 60 * 1000);

const fam = config.widgetFamily || "medium";

if (fam === "accessoryRectangular") {
  const l1 = w.addText((mood === "done" ? "✅ " : streak > 0 ? "🔥 " : "💨 ") + streak + " дн. • " + dailyDone + "/" + dailyTarget);
  l1.font = Font.boldSystemFont(12.5);
  const l2 = w.addText(headline);
  l2.font = Font.mediumSystemFont(11);
  l2.lineLimit = 2;
  const l3 = w.addText("⏳ " + hoursLeft + " ч • " + wordsLeft + " слов");
  l3.font = Font.systemFont(10.5);
} else if (fam === "small") {
  const top = w.addStack();
  top.centerAlignContent();
  const sBadge = top.addText((streak > 0 ? "🔥 " : "💨 ") + streak + " дн.");
  sBadge.font = Font.boldSystemFont(13);
  sBadge.textColor = streak > 0 ? new Color("#FDE047") : new Color("#CBD5E1");
  top.addSpacer();
  if (statusArtImg) {
    const im = top.addImage(statusArtImg);
    im.imageSize = new Size(42, 42);
    im.cornerRadius = 11;
  }
  w.addSpacer(6);
  const hTxt = w.addText(headline);
  hTxt.font = Font.boldSystemFont(13);
  hTxt.textColor = Color.white();
  hTxt.lineLimit = 3;
  hTxt.minimumScaleFactor = 0.72;
  w.addSpacer();
  const fTxt = w.addText("⏳ " + hoursLeft + " ч • " + wordsLeft + " сл.");
  fTxt.font = Font.semiboldSystemFont(10.5);
  fTxt.textColor = new Color("#FFFFFF", 0.78);
  fTxt.lineLimit = 1;
} else {
  // Medium / Large — Clean Apple-style layout with optional 3D status icon on the right
  const body = w.addStack();
  body.layoutHorizontally();
  body.centerAlignContent();

  const left = body.addStack();
  left.layoutVertically();

  const top = left.addStack();
  top.centerAlignContent();
  const brandTxt = top.addText(raw.brand || ${JSON.stringify(brandName)});
  brandTxt.font = Font.boldSystemFont(12);
  brandTxt.textColor = new Color("#FFFFFF", 0.8);
  top.addSpacer(8);
  const streakTxt = top.addText((streak > 0 ? "🔥 " : "💨 ") + streak + " дн. • " + dailyDone + "/" + dailyTarget);
  streakTxt.font = Font.boldSystemFont(12);
  streakTxt.textColor = streak > 0 ? new Color("#FDE047") : new Color("#CBD5E1");

  left.addSpacer(5);

  const headEl = left.addText(headline);
  headEl.font = Font.boldSystemFont(statusArtImg ? 14.5 : 15.5);
  headEl.textColor = Color.white();
  headEl.lineLimit = 3;
  headEl.minimumScaleFactor = 0.76;

  left.addSpacer(7);

  // Progress bar
  const barW = statusArtImg ? 195 : 285;
  const ctx = new DrawContext();
  ctx.size = new Size(barW, 7);
  ctx.opaque = false;
  ctx.respectScreenScale = true;
  ctx.setFillColor(new Color("#FFFFFF", 0.22));
  const bgPath = new Path();
  bgPath.addRoundedRect(new Rect(0, 0, barW, 7), 3.5, 3.5);
  ctx.addPath(bgPath);
  ctx.fillPath();
  const pct = Math.min(1, dailyDone / dailyTarget);
  if (pct > 0) {
    ctx.setFillColor(mood === "done" ? new Color("#34D399") : new Color("#38BDF8"));
    const fgPath = new Path();
    fgPath.addRoundedRect(new Rect(0, 0, Math.max(7, barW * pct), 7), 3.5, 3.5);
    ctx.addPath(fgPath);
    ctx.fillPath();
  }
  const barImg = left.addImage(ctx.getImage());
  barImg.imageSize = new Size(barW, 7);

  left.addSpacer(6);

  const footEl = left.addText("⏳ До цели: " + hoursLeft + " ч • " + topicsLeft + " юнитов • " + wordsLeft + " слов");
  footEl.font = Font.semiboldSystemFont(10.8);
  footEl.textColor = new Color("#FFFFFF", 0.82);
  footEl.lineLimit = 1;
  footEl.minimumScaleFactor = 0.8;

  if (statusArtImg) {
    body.addSpacer(10);
    const art = body.addImage(statusArtImg);
    art.imageSize = new Size(86, 86);
    art.cornerRadius = 18;
  }
}

if (config.runsInWidget) {
  Script.setWidget(w);
} else {
  await w.presentMedium();
  if (fromUrl && OPEN_SAFARI_ON_TAP) Safari.open(APP_URL);
}
Script.complete();
`;
}
