// Web Speech API wrapper with iOS System Premium Voice support (Zoe/Ava/Siri) + Smart Natural Voice Ranking

const voiceListeners = new Set();

function getFreshVoices() {
  if (!("speechSynthesis" in window)) return [];
  return window.speechSynthesis.getVoices() || [];
}

if ("speechSynthesis" in window) {
  getFreshVoices();
  window.speechSynthesis.onvoiceschanged = () => {
    voiceListeners.forEach((cb) => {
      try { cb(getFreshVoices()); } catch (_) {}
    });
  };
}

export function onVoicesUpdated(cb) {
  voiceListeners.add(cb);
  return () => voiceListeners.delete(cb);
}

const NOVELTY_VOICES = /albert|bad news|bahh|bells|boing|bubbles|cellos|eddy|flo|fred|good news|grandma|grandpa|jester|junior|kathy|organ|ralph|reed|rocko|sandy|shelley|superstar|trinoids|whisper|wobble|zarvox/i;

function isAppleMobile() {
  return /iPhone|iPad|iPod/i.test(navigator.userAgent || "") ||
    (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
}

function scoreVoice(voice, targetLang) {
  const name = voice.name || "";
  const vLang = (voice.lang || "").toLowerCase();
  const exact = targetLang.toLowerCase();
  const short = exact.split("-")[0];

  if (!vLang.startsWith(short)) return -999;
  if (NOVELTY_VOICES.test(name)) return -200;

  let score = 0;
  if (vLang === exact) score += 40;
  else score += 15;

  if (/premium|natural|neural|siri/i.test(name)) score += 120;
  if (/enhanced/i.test(name)) score += 95;
  if (/^google\s/i.test(name)) score += 85;
  if (/(ava|zoe|evan|jamie|stephanie|matilda|allison|tom|serena|anna|petra|viktor|markus|nicky|aaron)/i.test(name)) score += 55;
  if (/microsoft.*online/i.test(name)) score += 105;
  if (/^samantha$/i.test(name) || /^alex$/i.test(name) || /compact/i.test(name)) score -= 25;

  return score;
}

export function getAvailableVoicesForLang(langCode = "en") {
  const voices = getFreshVoices();
  const prefix = langCode.toLowerCase().split("-")[0];
  return voices
    .filter((v) => (v.lang || "").toLowerCase().startsWith(prefix) && !NOVELTY_VOICES.test(v.name || ""))
    .sort((a, b) => scoreVoice(b, langCode) - scoreVoice(a, langCode));
}

export function pickBestVoice(lang = "en-US", preferredName = "") {
  // "__system__" intentionally returns null so iOS/macOS uses the user's chosen system Premium voice (e.g. Zoe)!
  if (preferredName === "__system__") return null;

  const voices = getFreshVoices();
  if (!voices.length) return null;

  if (preferredName) {
    const exactMatch = voices.find((v) => v.name === preferredName);
    if (exactMatch) return exactMatch;
  }

  let best = null;
  let bestScore = -999;
  for (const v of voices) {
    const sc = scoreVoice(v, lang);
    if (sc > bestScore) {
      bestScore = sc;
      best = v;
    }
  }

  // On iOS, Safari hides downloaded Premium voices (like Zoe/Ava) from getVoices().
  // If getVoices() only exposes low-tier compact voices (score < 90), leave voice=null so iOS uses the system default!
  if (isAppleMobile() && !preferredName && bestScore < 90) {
    return null;
  }
  return best;
}

export function speakText(text, { lang = "en-US", rate = 1.0, voiceName = "" } = {}) {
  if (!text || !("speechSynthesis" in window)) return false;
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = lang;
  utter.rate = Math.max(0.5, Math.min(1.5, Number(rate) || 1.0));

  const chosen = pickBestVoice(lang, voiceName);
  if (chosen) utter.voice = chosen;

  window.speechSynthesis.speak(utter);
  return true;
}

export function stopSpeaking() {
  if ("speechSynthesis" in window) window.speechSynthesis.cancel();
}

export function isSpeechRecognitionSupported() {
  return Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);
}

export function createSpeechRecognizer({ lang = "en-US", onInterim, onFinal, onError, onEnd }) {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) return null;

  const rec = new SR();
  rec.lang = lang;
  rec.continuous = false;
  rec.interimResults = true;
  rec.maxAlternatives = 1;

  let finalTranscript = "";

  rec.onresult = (event) => {
    let interim = "";
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const chunk = event.results[i][0].transcript;
      if (event.results[i].isFinal) {
        finalTranscript += chunk + " ";
      } else {
        interim += chunk;
      }
    }
    const combined = (finalTranscript + interim).trim();
    if (onInterim) onInterim(combined);
  };

  rec.onerror = (event) => {
    if (onError) onError(event.error || "speech_error");
  };

  rec.onend = () => {
    if (onFinal && finalTranscript.trim()) {
      onFinal(finalTranscript.trim());
    }
    if (onEnd) onEnd(finalTranscript.trim());
  };

  return rec;
}
