// Speech Engine:
// 1) Crisp native browser English/German voice ranking (NEVER falls back to Russian locale voice!)
// 2) Optional Studio-Grade Gemini AI Voice (Kore / Puck / Aoede / Charon) using user's Gemini API key,
//    with PCM->WAV browser playback, speed control (0.75x/1x/1.25x), in-memory audio cache, and seamless offline fallback.

const voiceListeners = new Set();
const audioCache = new Map(); // cacheKey -> blobUrl
let currentAudio = null;

let speechConfig = {
  geminiApiKey: "",
  ttsVoiceEn: "",
  ttsVoiceDe: "",
};

export function configureSpeech(settings = {}) {
  speechConfig = {
    geminiApiKey: (settings.gemini_api_key || "").trim(),
    ttsVoiceEn: settings.tts_voice_en || "",
    ttsVoiceDe: settings.tts_voice_de || "",
  };
}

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

const NOVELTY_VOICES = /albert|bad news|bahh|bells|boing|bubbles|cellos|eddy|flo|fred|good news|grandma|grandpa|jester|junior|kathy|organ|ralph|reed|rocko|sandy|shelley|superstar|trinoids|whisper|wobble|zarvox|альберт|плохие новости|хорошие новости|бах|колокольчик|прыг-скок|пузырьки|виолончель|эдди|фло|фред|бабушка|дедушка|шутник|джуниор|кэти|орган|ральф|рид|рокко|сэнди|шелли|суперзвезда|триноид|шепот|шёпот|воббл|зарвокс/i;

const HUMAN_VOICE_WHITELIST = /(zoe|зои|ava|ава|evan|эван|jamie|джейми|stephanie|стефани|matilda|матильда|allison|эллисон|nicky|никки|aaron|аарон|arthur|артур|martha|марта|serena|серена|daniel|дэниэл|samantha|саманта|karen|карен|moira|мойра|tessa|тесса|rishi|риши|fiona|фиона|tom|том|anna|анна|petra|петра|viktor|виктор|markus|маркус|siri|google|microsoft|premium|enhanced|natural|neural|высшее качество|улучшен)/i;

function scoreVoice(voice, targetLang) {
  const name = voice.name || "";
  const uri = voice.voiceURI || "";
  const combined = `${name} ${uri}`;
  const vLang = (voice.lang || "").toLowerCase();
  const exact = targetLang.toLowerCase();
  const short = exact.split("-")[0];

  if (!vLang.startsWith(short)) return -999;
  if (NOVELTY_VOICES.test(name)) return -500;
  if (!HUMAN_VOICE_WHITELIST.test(combined)) return -300;

  let score = 0;
  if (vLang === exact) score += 45;
  else score += 15;

  // Highest tier: Premium / Высшее качество / Enhanced / Neural / Natural / Siri (check both name & voiceURI!)
  if (/premium|высшее качество|natural|neural|siri/i.test(combined)) score += 160;
  if (/enhanced|улучшен/i.test(combined)) score += 120;
  if (/microsoft.*online/i.test(combined)) score += 115;
  if (/^google\s/i.test(name)) score += 100;
  if (/(zoe|зои|ava|ава|evan|эван|jamie|джейми|stephanie|стефани|nicky|никки|aaron|аарон|arthur|артур|martha|марта|serena|серена|daniel|дэниэл|anna|анна|petra|петра)/i.test(name)) score += 70;
  if (/(karen|карен|moira|мойра|tessa|тесса|rishi|риши|fiona|фиона)/i.test(name)) score += 35;
  if (/super-compact/i.test(uri)) score -= 35;
  else if (/^(samantha|саманта|alex|алекс)$/i.test(name.trim()) || /compact|компакт/i.test(combined)) score -= 20;

  return score;
}

export function getAvailableVoicesForLang(langCode = "en") {
  const voices = getFreshVoices();
  const prefix = langCode.toLowerCase().split("-")[0];
  const sorted = voices
    .filter((v) => {
      const name = v.name || "";
      const uri = v.voiceURI || "";
      const vLang = (v.lang || "").toLowerCase();
      return vLang.startsWith(prefix) && !NOVELTY_VOICES.test(name) && HUMAN_VOICE_WHITELIST.test(`${name} ${uri}`);
    })
    .sort((a, b) => scoreVoice(b, langCode) - scoreVoice(a, langCode));

  // Deduplicate iOS duplicate display names (keep the highest-quality voiceURI for each name+lang)
  const seen = new Set();
  const unique = [];
  for (const v of sorted) {
    const key = `${(v.name || "").toLowerCase()}|${(v.lang || "").toLowerCase()}`;
    if (seen.has(key)) continue;
    seen.add(key);
    unique.push(v);
  }
  return unique;
}

export function pickBestVoice(lang = "en-US", preferredName = "") {
  const voices = getFreshVoices();
  if (!voices.length) return null;

  if (preferredName && !preferredName.startsWith("gemini:") && preferredName !== "__system__") {
    // Prefer matching by voiceURI first, otherwise pick the highest-scoring voice with that display name
    const byUri = voices.find((v) => v.voiceURI === preferredName);
    if (byUri) return byUri;
    const byName = voices
      .filter((v) => v.name === preferredName)
      .sort((a, b) => scoreVoice(b, lang) - scoreVoice(a, lang));
    if (byName.length) return byName[0];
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
  return best;
}

// Convert base64 raw 16-bit PCM (L16) from Gemini TTS to a playable WAV Blob URL
function pcmBase64ToWavBlobUrl(base64Data, sampleRate = 24000) {
  const bin = atob(base64Data);
  const pcmLen = bin.length;
  const buffer = new ArrayBuffer(44 + pcmLen);
  const view = new DataView(buffer);

  const writeStr = (off, str) => {
    for (let i = 0; i < str.length; i++) view.setUint8(off + i, str.charCodeAt(i));
  };
  writeStr(0, "RIFF");
  view.setUint32(4, 36 + pcmLen, true);
  writeStr(8, "WAVE");
  writeStr(12, "fmt ");
  view.setUint32(16, 16, true);
  view.setUint16(20, 1, true); // PCM
  view.setUint16(22, 1, true); // mono
  view.setUint32(24, sampleRate, true);
  view.setUint32(28, sampleRate * 2, true);
  view.setUint16(32, 2, true);
  view.setUint16(34, 16, true);
  writeStr(36, "data");
  view.setUint32(40, pcmLen, true);

  const bytes = new Uint8Array(buffer, 44);
  for (let i = 0; i < pcmLen; i++) bytes[i] = bin.charCodeAt(i);

  const blob = new Blob([buffer], { type: "audio/wav" });
  return URL.createObjectURL(blob);
}

async function speakViaGeminiTTS(text, voicePersona, rate, apiKey) {
  const cacheKey = `${voicePersona}:${text.trim()}`;
  let blobUrl = audioCache.get(cacheKey);

  if (!blobUrl) {
    const models = ["gemini-3.8-flash-tts", "gemini-2.5-flash-preview-tts"];
    let audioPart = null;

    for (const model of models) {
      try {
        const res = await fetch(
          `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`,
          {
            method: "POST",
            headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
            body: JSON.stringify({
              contents: [{ parts: [{ text }] }],
              generationConfig: {
                responseModalities: ["AUDIO"],
                speechConfig: {
                  voiceConfig: { prebuiltVoiceConfig: { voiceName: voicePersona } },
                },
              },
            }),
          }
        );
        if (!res.ok) continue;
        const data = await res.json();
        const parts = data?.candidates?.[0]?.content?.parts || [];
        audioPart = parts.find((p) => p.inlineData?.data);
        if (audioPart) break;
      } catch (_) {}
    }

    if (!audioPart) return false;
    const mime = audioPart.inlineData.mimeType || "audio/L16;rate=24000";
    if (mime.includes("L16") || mime.includes("pcm")) {
      const rateMatch = mime.match(/rate=(\d+)/);
      const sr = rateMatch ? Number(rateMatch[1]) : 24000;
      blobUrl = pcmBase64ToWavBlobUrl(audioPart.inlineData.data, sr);
    } else {
      const bin = atob(audioPart.inlineData.data);
      const arr = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
      blobUrl = URL.createObjectURL(new Blob([arr], { type: mime }));
    }
    // Keep cache bounded
    if (audioCache.size > 60) {
      const firstKey = audioCache.keys().next().value;
      URL.revokeObjectURL(audioCache.get(firstKey));
      audioCache.delete(firstKey);
    }
    audioCache.set(cacheKey, blobUrl);
  }

  stopSpeaking();
  currentAudio = new Audio(blobUrl);
  currentAudio.playbackRate = Math.max(0.5, Math.min(1.5, Number(rate) || 1.0));
  await currentAudio.play();
  return true;
}

function speakViaBrowser(text, lang, rate, voiceName) {
  if (!("speechSynthesis" in window)) return false;
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = lang;
  utter.rate = Math.max(0.5, Math.min(1.5, Number(rate) || 1.0));
  const chosen = pickBestVoice(lang, voiceName);
  if (chosen) utter.voice = chosen;
  window.speechSynthesis.speak(utter);
  return true;
}

export function speakText(text, { lang = "en-US", rate = 1.0, voiceName = "" } = {}) {
  if (!text) return false;
  stopSpeaking();

  const effectiveVoice = voiceName || (lang.startsWith("de") ? speechConfig.ttsVoiceDe : speechConfig.ttsVoiceEn) || "";
  if (effectiveVoice.startsWith("gemini:") && speechConfig.geminiApiKey) {
    const persona = effectiveVoice.split(":")[1] || "Aoede";
    speakViaGeminiTTS(text, persona, rate, speechConfig.geminiApiKey).then((ok) => {
      if (!ok) speakViaBrowser(text, lang, rate, "");
    }).catch(() => {
      speakViaBrowser(text, lang, rate, "");
    });
    return true;
  }

  return speakViaBrowser(text, lang, rate, effectiveVoice);
}

let dialogueCancelToken = 0;

const FEMALE_VOICE_HINTS = /(zoe|зои|ava|ава|samantha|саманта|stephanie|стефани|serena|серена|martha|марта|karen|карен|moira|мойра|tessa|тесса|fiona|фиона|allison|эллисон|nicky|никки|matilda|матильда|anna|анна|petra|петра|victoria|kate|susan|aria|jenny|aoede|kore)/i;
const MALE_VOICE_HINTS = /(daniel|дэниэл|arthur|артур|evan|эван|jamie|джейми|aaron|аарон|tom|том|rishi|риши|alex|алекс|oliver|george|markus|маркус|viktor|виктор|guy|ryan|puck|charon)/i;

export function pickDistinctDialogueVoices(speakers = [], baseLang = "en") {
  const pool = getAvailableVoicesForLang(baseLang);
  const usedUris = new Set();
  const result = {};

  speakers.forEach((sp, idx) => {
    const wantAccent = (sp.accent || (baseLang === "de" ? "de-DE" : idx % 2 === 0 ? "en-GB" : "en-US")).toLowerCase();
    const wantGender = (sp.gender || (idx % 2 === 0 ? "female" : "male")).toLowerCase();

    let best = null;
    let bestScore = -9999;

    for (const v of pool) {
      let sc = scoreVoice(v, wantAccent);
      const nameUri = `${v.name || ""} ${v.voiceURI || ""}`;
      if (usedUris.has(v.voiceURI)) sc -= 220;
      if ((v.lang || "").toLowerCase() === wantAccent) sc += 80;
      if (wantGender === "female" && FEMALE_VOICE_HINTS.test(nameUri)) sc += 90;
      if (wantGender === "male" && MALE_VOICE_HINTS.test(nameUri)) sc += 90;
      if (wantGender === "female" && MALE_VOICE_HINTS.test(nameUri)) sc -= 60;
      if (wantGender === "male" && FEMALE_VOICE_HINTS.test(nameUri)) sc -= 60;

      if (sc > bestScore) {
        bestScore = sc;
        best = v;
      }
    }

    if (best) usedUris.add(best.voiceURI);
    // Subtle natural pitch fallback if two speakers had to share a single installed voice
    const sharedVoice = Boolean(best && Object.values(result).some((r) => r.voice && r.voice.voiceURI === best.voiceURI));
    result[sp.id] = {
      voice: best,
      lang: sp.accent || (baseLang === "de" ? "de-DE" : "en-US"),
      pitch: sharedVoice ? (wantGender === "male" ? 0.88 : 1.1) : 1.0,
      voiceLabel: best ? `${best.name} (${best.lang})` : sp.accent || baseLang.toUpperCase(),
    };
  });

  return result;
}

export function playDialogueSequence(
  turns = [],
  speakers = [],
  { lang = "en", rate = 1.0, startIndex = 0, onTurnStart = null, onComplete = null, onStop = null } = {}
) {
  stopSpeaking();
  const myToken = ++dialogueCancelToken;
  if (!turns.length || !("speechSynthesis" in window)) {
    if (onComplete) onComplete();
    return { stop: () => stopSpeaking() };
  }

  const voiceMap = pickDistinctDialogueVoices(speakers, lang);
  let i = Math.max(0, startIndex);

  const speakNext = () => {
    if (myToken !== dialogueCancelToken) {
      if (onStop) onStop();
      return;
    }
    if (i >= turns.length) {
      if (onComplete) onComplete();
      return;
    }
    const turn = turns[i];
    const cfg = voiceMap[turn.speaker] || Object.values(voiceMap)[0] || { voice: null, lang: lang === "de" ? "de-DE" : "en-US", pitch: 1.0 };
    if (onTurnStart) onTurnStart(i, turn, cfg);

    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(turn.text || "");
    utter.lang = cfg.lang;
    utter.rate = Math.max(0.6, Math.min(1.4, Number(rate) || 1.0));
    utter.pitch = cfg.pitch || 1.0;
    if (cfg.voice) utter.voice = cfg.voice;

    utter.onend = () => {
      if (myToken !== dialogueCancelToken) return;
      i += 1;
      setTimeout(speakNext, 260);
    };
    utter.onerror = () => {
      if (myToken !== dialogueCancelToken) return;
      i += 1;
      setTimeout(speakNext, 180);
    };
    window.speechSynthesis.speak(utter);
  };

  speakNext();
  return {
    stop: () => {
      dialogueCancelToken++;
      stopSpeaking();
      if (onStop) onStop();
    },
    voiceMap,
  };
}

export function stopSpeaking() {
  dialogueCancelToken++;
  if (currentAudio) {
    try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {}
    currentAudio = null;
  }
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
