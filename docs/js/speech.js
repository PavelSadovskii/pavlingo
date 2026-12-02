// Web Speech API wrapper for TTS (Text-to-Speech) & STT (Speech-to-Text)

let cachedVoices = [];
function loadVoices() {
  if (!("speechSynthesis" in window)) return [];
  cachedVoices = window.speechSynthesis.getVoices() || [];
  return cachedVoices;
}
if ("speechSynthesis" in window) {
  loadVoices();
  window.speechSynthesis.onvoiceschanged = loadVoices;
}

export function speakText(text, { lang = "en-US", rate = 1.0 } = {}) {
  if (!text || !("speechSynthesis" in window)) return false;
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = lang;
  utter.rate = Math.max(0.5, Math.min(1.5, Number(rate) || 1.0));

  const voices = cachedVoices.length ? cachedVoices : loadVoices();
  const exactPrefix = lang.toLowerCase();
  const shortLang = exactPrefix.split("-")[0];
  // Prefer high-quality Apple/Google/natural voices
  const preferred =
    voices.find((v) => v.lang.toLowerCase() === exactPrefix && /samantha|daniel|karen|serena|anna|google|natural|enhanced|premium/i.test(v.name)) ||
    voices.find((v) => v.lang.toLowerCase() === exactPrefix) ||
    voices.find((v) => v.lang.toLowerCase().startsWith(shortLang));
  if (preferred) utter.voice = preferred;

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
