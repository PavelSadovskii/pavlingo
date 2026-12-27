import { api } from "../api.js";
import { getAvailableVoicesForLang, onVoicesUpdated, speakText } from "../speech.js";
import { buildScriptableSyncUrl, computeWidgetPresentation, generateScriptableCode, getLastCloudSyncLabel, pullBackupFromGist, syncCloudAll, syncWidgetToGist } from "../widget_sync.js";

function escapeHtml(s = "") {
  return String(s).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

export async function renderSettings(root, ctx) {
  const { data, params = {}, applySettings, toast, refresh } = ctx;
  const s = data.settings;
  const lang = data.language;
  const gp = data.goal_progress || {
    title: s.goal_title || "Уверенный C1 для учёбы в JKU AI",
    daily_done: 0, daily_target: Number(s.daily_quest_target || 30), daily_remaining: 30, daily_pct: 0,
    practiced_today: false, daily_completed: false,
    hours_left: 120, words_left: 1000, topics_left: 14, drills_left: 1500, overall_pct: 0,
  };
  let lanIp = "127.0.0.1";
  let isStatic = false;
  try {
    const h = await api.health();
    lanIp = h.lan_ip || "127.0.0.1";
    isStatic = h.mode === "static_pwa";
  } catch (_) {}
  const port = window.location.port || "8765";
  const mobileUrl = isStatic ? window.location.href.split("#")[0] : `http://${lanIp}:${port}`;
  const publicAppUrl = window.location.hostname.endsWith("github.io")
    ? window.location.href.split("#")[0]
    : "https://pavelsadovskii.github.io/pavlingo/";
  const localWidgetApi = !isStatic && lanIp !== "127.0.0.1" ? `http://${lanIp}:${port}/api/widget?lang=${lang}` : "";
  const widgetPayload = await api.getWidgetPayload(lang);
  const scriptableUrl = buildScriptableSyncUrl(widgetPayload);

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Настройки студии</h1>
        <p class="page-subtitle">Название приложения, светлая/тёмная тема Apple, подключение Gemini API и установка на iPhone</p>
      </div>
    </div>

    <div class="grid-2">
      <!-- Персонализация, Название и Тема -->
      <form class="card form-stack" id="brand-theme-form">
        <div class="section-title"><span>Бренд и внешний вид</span></div>

        <label class="field">
          <span>Название приложения (можно поменять в любой момент)</span>
          <input type="text" id="set-brand" value="${escapeHtml(s.brand_name || "Pavlingo")}" placeholder="Pavlingo / Pavenglish / PavFlow..." />
        </label>
        <div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:-6px;">
          ${["Pavlingo", "Pavenglish", "PavFlow", "PavLex", "LinguaOS"]
            .map((name) => `<button type="button" class="chip-btn" data-brand-preset="${name}">${name}</button>`)
            .join("")}
        </div>

        <label class="field">
          <span>Тема оформления (macOS / iOS)</span>
          <div class="segmented" id="theme-seg">
            <button type="button" class="seg-btn ${s.theme === "light" ? "active" : ""}" data-th="light">☀️ Светлая</button>
            <button type="button" class="seg-btn ${s.theme === "dark" ? "active" : ""}" data-th="dark">🌙 Тёмная</button>
            <button type="button" class="seg-btn ${s.theme === "system" || !s.theme ? "active" : ""}" data-th="system">💻 Как в системе</button>
          </div>
        </label>

        <div class="form-row-2">
          <label class="field">
            <span>Заданий в дневном квесте</span>
            <input type="number" id="set-daily-quest" min="5" max="100" value="${escapeHtml(s.daily_quest_target || "30")}" />
          </label>
          <label class="field">
            <span>Новых слов в день (SRS)</span>
            <input type="number" id="set-new-words" min="5" max="200" value="${escapeHtml(s.daily_new_words_limit || "50")}" />
          </label>
        </div>
        <input type="hidden" id="set-goal-xp" value="${escapeHtml(s.daily_goal_xp || "60")}" />

        <label class="field">
          <span>Акцент English (TTS)</span>
          <select id="set-accent-en">
            <option value="en-US" ${s.tts_accent_en === "en-US" ? "selected" : ""}>🇺🇸 American (en-US)</option>
            <option value="en-GB" ${s.tts_accent_en === "en-GB" ? "selected" : ""}>🇬🇧 British (en-GB)</option>
          </select>
        </label>

        <label class="field">
          <span>Голос озвучки English</span>
          <div style="display:flex; gap:8px;">
            <select id="set-voice-en" style="flex:1;"></select>
            <button type="button" class="btn secondary sm" id="test-voice-btn">🔊 Тест</button>
          </div>
        </label>
        <div style="font-size:12px; color:var(--text-secondary); margin-top:-6px; background:var(--bg-canvas); padding:9px 11px; border-radius:11px; border:1px solid var(--border-hairline);">
          💡 <strong>Без акцента на iPhone:</strong> выберите <strong>🎙️ Gemini AI (Aoede / Puck / Kore)</strong> — звучит как живой диктор (использует ваш ключ Gemini и кэширует фразы), <strong>или</strong> выберите бесплатный встроенный английский голос устройства (лучшие на iPhone: <strong>Nicky, Aaron, Arthur, Martha, Daniel</strong>).
        </div>

        <div class="form-row-2">
          <label class="field">
            <span>Скорость речи по умолчанию</span>
            <select id="set-rate">
              <option value="0.75" ${s.tts_rate === "0.75" ? "selected" : ""}>0.75x (медленно)</option>
              <option value="0.9" ${s.tts_rate === "0.9" ? "selected" : ""}>0.9x</option>
              <option value="1.0" ${s.tts_rate === "1.0" || !s.tts_rate ? "selected" : ""}>1.0x (обычно)</option>
              <option value="1.15" ${s.tts_rate === "1.15" ? "selected" : ""}>1.15x (быстро)</option>
            </select>
          </label>
          <label class="field">
            <span>Автоозвучка ответов</span>
            <select id="set-autoplay">
              <option value="true" ${s.auto_play_audio !== "false" ? "selected" : ""}>Включена</option>
              <option value="false" ${s.auto_play_audio === "false" ? "selected" : ""}>Выключена</option>
            </select>
          </label>
        </div>

        <button type="submit" class="btn primary">Сохранить внешний вид</button>
      </form>

      <!-- Подключение Gemini API / OpenAI / Ollama -->
      <form class="card form-stack" id="ai-form">
        <div class="section-title">
          <span>Гибридный AI (Gemini / Ollama)</span>
          <span class="pill ${s.has_gemini_key ? "green" : "orange"}">${s.has_gemini_key ? "Ключ задан" : "Offline Smart"}</span>
        </div>

        <div style="font-size:13px; color:var(--text-secondary); background:var(--bg-canvas); padding:11px 13px; border-radius:13px; border:1px solid var(--border-hairline);">
          Подписка <strong>Google AI Pro</strong> даёт расширенный веб-Gemini, а для приложений нужен API-ключ из <strong>Google AI Studio (aistudio.google.com)</strong> — для <code>gemini-3.5-flash-lite</code> есть бесплатный лимит и поддержка PDF! Без ключа приложение также полностью работает в автономном режиме.
        </div>

        <label class="field">
          <span>AI-провайдер</span>
          <select id="set-provider">
            <option value="gemini" ${s.ai_provider === "gemini" ? "selected" : ""}>Google Gemini API (Рекомендую)</option>
            <option value="ollama" ${s.ai_provider === "ollama" ? "selected" : ""}>Локальная Ollama на Mac (100% бесплатно)</option>
            <option value="openai" ${s.ai_provider === "openai" ? "selected" : ""}>OpenAI API</option>
            <option value="offline" ${s.ai_provider === "offline" ? "selected" : ""}>Только автономный режим (без AI)</option>
          </select>
        </label>

        <label class="field">
          <span>Gemini API Key</span>
          <input type="password" id="set-gemini-key" value="${escapeHtml(s.gemini_api_key || "")}" placeholder="AQ.Ab... или AIzaSy..." autocomplete="off" />
        </label>

        <div class="form-row-2">
          <label class="field">
            <span>Модель Gemini</span>
            <select id="set-gemini-model">
              <option value="gemini-3.5-flash-lite" ${s.gemini_model === "gemini-3.5-flash-lite" || !s.gemini_model ? "selected" : ""}>gemini-3.5-flash-lite (Рекомендую, PDF + быстрая)</option>
              <option value="gemini-3.1-flash-lite" ${s.gemini_model === "gemini-3.1-flash-lite" ? "selected" : ""}>gemini-3.1-flash-lite</option>
              <option value="gemini-3.1-pro-preview" ${s.gemini_model === "gemini-3.1-pro-preview" ? "selected" : ""}>gemini-3.1-pro-preview (глубокий разбор)</option>
              <option value="gemini-2.5-pro" ${s.gemini_model === "gemini-2.5-pro" ? "selected" : ""}>gemini-2.5-pro</option>
            </select>
          </label>
          <label class="field">
            <span>Ollama модель (если выбрана Ollama)</span>
            <input type="text" id="set-ollama-model" value="${escapeHtml(s.ollama_model || "llama3.1")}" />
          </label>
        </div>

        <div style="display:flex; gap:10px; flex-wrap:wrap;">
          <button type="submit" class="btn primary">Сохранить AI</button>
          <button type="button" class="btn secondary" id="test-ai-btn">Проверить соединение</button>
        </div>
        <div id="ai-test-out" style="font-size:13px;"></div>
      </form>

      <!-- Установка на iPhone как приложение (PWA) -->
      <div class="card form-stack">
        <div class="section-title"><span>📱 Как заниматься на iPhone как в приложении</span></div>
        <p style="margin:0; font-size:14px; color:var(--text-secondary);">
          Пока сервер запущен на вашем Mac в той же Wi-Fi сети, откройте этот адрес в <strong>Safari на iPhone</strong>:
        </p>
        <div style="padding:12px 14px; border-radius:14px; background:var(--bg-canvas); border:1px solid var(--border-strong); font-family:var(--font-mono); font-size:15px; font-weight:700; color:var(--accent); display:flex; justify-content:space-between; align-items:center; gap:8px;">
          <span>${escapeHtml(mobileUrl)}</span>
          <button class="chip-btn" id="copy-lan-btn">Копировать</button>
        </div>
        <ol style="margin:0; padding-left:18px; font-size:13.5px; color:var(--text-secondary); display:flex; flex-direction:column; gap:5px;">
          <li>Откройте ссылку выше в <strong>Safari</strong> на iPhone.</li>
          <li>Нажмите кнопку <strong>«Поделиться»</strong> (квадрат со стрелкой вверх).</li>
          <li>Выберите <strong>«На экран „Домой“»</strong> — появится иконка, и приложение откроется на весь экран без панели браузера!</li>
        </ol>
      </div>

      <!-- Бэкап и импорт прогресса -->
      <div class="card form-stack">
        <div class="section-title"><span>💾 Бэкап прогресса и словаря</span></div>
        <p style="margin:0; font-size:14px; color:var(--text-secondary);">
          Все данные хранятся локально. Вы можете в любой момент скачать резервную копию в JSON или восстановить словарь.
        </p>
        <div style="display:flex; gap:10px; flex-wrap:wrap;">
          <button class="btn secondary" id="export-json-btn">Скачать бэкап (.json)</button>
          <label class="btn secondary" style="cursor:pointer;">
            Импортировать бэкап
            <input type="file" id="import-json-file" accept=".json" hidden />
          </label>
        </div>
      </div>
    </div>

    <!-- Виджет на рабочий стол iPhone + Авто-синхронизация -->
    <div class="card form-stack" id="widget-studio-card" style="margin-top:20px;">
      <div class="section-title">
        <span>📱 Виджет на экран iPhone (динамические фразы + авто-обнуление страйка)</span>
        <span class="pill ${s.has_gist_token ? "green" : "blue"}">${s.has_gist_token ? "Авто-обновление 24/7" : "Scriptable iOS v2"}</span>
      </div>

      <p style="margin:0; font-size:14px; color:var(--text-secondary);">
        Виджет сам меняет <strong>фразы и минималистичную 3D-иконку статуса</strong> (часы, песочные часы в огне, погасший огонёк, молния, кубок) в зависимости от времени суток и прогресса. Иконку можно отключить, если хочется чистый текст. При пропуске 1 полного дня <strong>счётчик автоматически обнуляется до 0</strong>.
      </p>

      <!-- Live Interactive Widget Preview -->
      <div class="widget-preview-row">
        <div>
          <div class="ios-widget-mock judging" id="ios-widget-preview"></div>
          <div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:10px; align-items:center;">
            <button type="button" class="chip-btn active" data-wmood="">✨ Сейчас</button>
            <button type="button" class="chip-btn" data-wmood="judging">⏰ День</button>
            <button type="button" class="chip-btn" data-wmood="urgent">🔥 &lt;5 ч</button>
            <button type="button" class="chip-btn" data-wmood="sad">💨 0 дн.</button>
            <button type="button" class="chip-btn" data-wmood="working">⚡ В процессе</button>
            <button type="button" class="chip-btn" data-wmood="done">🏆 Готово</button>
            <button type="button" class="chip-btn" id="next-widget-phrase-btn">🎲 Другая фраза</button>
          </div>
        </div>

        <div class="widget-setup-steps">
          <div class="form-row-2" style="margin-bottom:8px;">
            <label class="field">
              <span>Имя в сообщениях виджета</span>
              <input type="text" id="set-user-name" value="${escapeHtml(s.user_name || "Павел")}" placeholder="Павел" />
            </label>
            <div class="field" style="justify-content:center; gap:6px;">
              <span>Оформление и нажатие</span>
              <label style="display:flex; align-items:center; gap:8px; font-size:12.5px; color:var(--text-primary); cursor:pointer;">
                <input type="checkbox" id="set-show-art" ${s.widget_show_art !== "false" ? "checked" : ""} />
                <span>Показывать 3D-иконку (часы / кубок / огонь)</span>
              </label>
              <label style="display:flex; align-items:center; gap:8px; font-size:12.5px; color:var(--text-primary); cursor:pointer;">
                <input type="checkbox" id="set-no-safari" ${s.widget_no_safari !== "false" ? "checked" : ""} />
                <span>Не открывать Safari при нажатии на виджет</span>
              </label>
            </div>
          </div>

          <strong style="font-size:13.5px;">Обновление виджета в Scriptable на iPhone:</strong>
          <ol style="margin:5px 0 12px; padding-left:18px; font-size:12.5px; color:var(--text-secondary); display:flex; flex-direction:column; gap:4px;">
            <li>Нажмите <strong>«📋 Скопировать новый код виджета»</strong> ниже.</li>
            <li>Откройте скрипт <code>PavlingoWidget</code> в <strong>Scriptable</strong>, замените старый код на новый.</li>
            <li>Нажмите ▶ один раз — свежие фразы и иконки сразу применятся и закэшируются в iCloud!</li>
          </ol>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button type="button" class="btn primary sm" id="copy-widget-code-btn">📋 Скопировать новый код виджета</button>
            <button type="button" class="btn secondary sm" id="download-widget-code-btn">⬇️ Скачать PavlingoWidget.js</button>
            <a class="btn secondary sm" href="${escapeHtml(scriptableUrl)}" id="push-scriptable-now-btn">📲 Обновить данные сейчас</a>
          </div>
        </div>
      </div>

      <!-- Free Two-Way Cloud Auto-Sync (Mac <-> iPhone) + Widget 24/7 via Secret GitHub Gist -->
      <form id="gist-sync-form" class="goal-editor-box" style="margin-top:6px;">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
          <strong style="font-size:14px;">☁️ Авто-синхронизация Mac ↔ iPhone + виджет 24/7 (GitHub Gist)</strong>
          <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap;">
            ${getLastCloudSyncLabel() ? `<span class="pill blue">Синхр.: ${escapeHtml(getLastCloudSyncLabel())}</span>` : ""}
            <span class="pill ${s.widget_gist_id ? "green" : "orange"}">${s.widget_gist_id ? "✓ Подключено" : "Не настроено"}</span>
          </div>
        </div>
        <p style="margin:0 0 10px; font-size:12.5px; color:var(--text-secondary); line-height:1.45;">
          Автоматически объединяет весь прогресс (пройденные главы и закладку учебника, слова SRS с интервалами 7→14→30→60 дн., страйк, задания дня, тексты и ошибки) <strong>без потерь</strong> при открытии приложения и после занятий. Чтобы подключить второе устройство: скопируйте связку на первом и вставьте на втором!
        </p>
        <div class="form-row-2" style="margin-bottom:10px;">
          <label class="field">
            <span>GitHub Token (только право gist)</span>
            <input type="password" id="set-gist-token" value="${escapeHtml(s.widget_gist_token || "")}" placeholder="ghp_... или github_pat_..." autocomplete="off" />
          </label>
          <label class="field">
            <span>Gist ID (создаётся сам при первом сохранении)</span>
            <input type="text" id="set-gist-id" value="${escapeHtml(s.widget_gist_id || "")}" placeholder="Оставьте пустым для авто-создания" />
          </label>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
          <button type="submit" class="btn primary sm">☁️ Синхронизировать сейчас</button>
          <button type="button" class="btn secondary sm" id="copy-sync-bundle-btn">📋 Скопировать связку для 2-го устройства</button>
          <button type="button" class="btn secondary sm" id="paste-sync-bundle-btn">📥 Вставить связку</button>
          <span id="gist-sync-status" style="font-size:12.5px; color:var(--text-secondary);"></span>
        </div>
      </form>
    </div>
  `;

  let selectedTheme = s.theme || "system";

  root.querySelectorAll("[data-brand-preset]").forEach((b) => {
    b.addEventListener("click", () => {
      root.querySelector("#set-brand").value = b.getAttribute("data-brand-preset");
    });
  });

  root.querySelectorAll("#theme-seg .seg-btn").forEach((b) => {
    b.addEventListener("click", () => {
      selectedTheme = b.getAttribute("data-th");
      root.querySelectorAll("#theme-seg .seg-btn").forEach((x) => x.classList.toggle("active", x === b));
      applySettings({ ...s, theme: selectedTheme });
    });
  });

  const populateVoices = () => {
    const sel = root.querySelector("#set-voice-en");
    if (!sel) return;
    const saved = s.tts_voice_en === "__system__" ? "" : (s.tts_voice_en || "");
    const curVal = sel.value || saved;
    const hasKey = Boolean(s.has_gemini_key || root.querySelector("#set-gemini-key")?.value?.trim());
    const geminiGroup = `<optgroup label="🎙️ Живой студийный голос Gemini AI ${hasKey ? "(готов!)" : "(вставьте ключ Gemini ниже)"}">
          <option value="gemini:Aoede" ${curVal === "gemini:Aoede" ? "selected" : ""}>🎙️ Gemini Aoede (мягкий женский)</option>
          <option value="gemini:Kore" ${curVal === "gemini:Kore" ? "selected" : ""}>🎙️ Gemini Kore (чёткий женский)</option>
          <option value="gemini:Puck" ${curVal === "gemini:Puck" ? "selected" : ""}>🎙️ Gemini Puck (живой мужской)</option>
          <option value="gemini:Charon" ${curVal === "gemini:Charon" ? "selected" : ""}>🎙️ Gemini Charon (спокойный мужской)</option>
        </optgroup>`;
    const browserVoices = getAvailableVoicesForLang("en");
    sel.innerHTML = `
      <option value="" ${!curVal ? "selected" : ""}>✨ Авто (лучший бесплатный английский голос)</option>
      ${geminiGroup}
      <optgroup label="📱 Бесплатные голоса устройства (0 токенов)">
        ${browserVoices
          .map(
            (v) => `<option value="${escapeHtml(v.voiceURI || v.name)}" ${curVal === v.voiceURI || curVal === v.name ? "selected" : ""}>${escapeHtml(v.name)} (${escapeHtml(v.lang)})</option>`
          )
          .join("")}
      </optgroup>
    `;
  };
  populateVoices();
  const unsubVoices = onVoicesUpdated(populateVoices);
  setTimeout(populateVoices, 400);
  ctx.onCleanup(() => unsubVoices());

  root.querySelector("#test-voice-btn")?.addEventListener("click", () => {
    const vName = root.querySelector("#set-voice-en")?.value || "";
    const acc = root.querySelector("#set-accent-en")?.value || "en-US";
    const rate = Number(root.querySelector("#set-rate")?.value || 1.0);
    speakText("This model generalizes well to unseen data, albeit at the cost of longer inference time.", {
      lang: acc,
      rate,
      voiceName: vName,
    });
  });

  root.querySelector("#brand-theme-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const updated = await api.saveSettings({
      brand_name: root.querySelector("#set-brand").value.trim() || "Pavlingo",
      theme: selectedTheme,
      daily_goal_xp: root.querySelector("#set-goal-xp").value,
      daily_quest_target: String(Math.max(5, Number(root.querySelector("#set-daily-quest")?.value || 30))),
      daily_new_words_limit: root.querySelector("#set-new-words").value,
      tts_accent_en: root.querySelector("#set-accent-en").value,
      tts_voice_en: root.querySelector("#set-voice-en")?.value || "",
      tts_rate: root.querySelector("#set-rate").value,
      auto_play_audio: root.querySelector("#set-autoplay").value,
    });
    applySettings(updated);
    toast("Настройки внешнего вида сохранены");
    await refresh({ silent: true });
  });

  root.querySelector("#ai-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const updated = await api.saveSettings({
      ai_provider: root.querySelector("#set-provider").value,
      gemini_api_key: root.querySelector("#set-gemini-key").value.trim(),
      gemini_model: root.querySelector("#set-gemini-model").value,
      ollama_model: root.querySelector("#set-ollama-model").value.trim(),
    });
    applySettings(updated);
    toast("Настройки AI сохранены");
    await refresh({ silent: true });
  });

  root.querySelector("#test-ai-btn").addEventListener("click", async () => {
    const out = root.querySelector("#ai-test-out");
    out.textContent = "Проверяем подключение...";
    out.style.color = "var(--text-secondary)";
    const res = await api.testAI({
      ai_provider: root.querySelector("#set-provider").value,
      gemini_api_key: root.querySelector("#set-gemini-key").value.trim(),
      gemini_model: root.querySelector("#set-gemini-model").value,
      ollama_model: root.querySelector("#set-ollama-model").value.trim(),
    });
    if (res.ok) {
      out.textContent = `✅ Успешно подключено (${res.provider}): ${res.reply}`;
      out.style.color = "var(--green)";
    } else {
      out.textContent = `⚠️ Не удалось подключиться: ${res.error}`;
      out.style.color = "var(--red)";
    }
  });

  root.querySelector("#copy-lan-btn")?.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(mobileUrl);
      toast("Ссылка скопирована!");
    } catch (_) {
      toast(mobileUrl);
    }
  });

  root.querySelector("#export-json-btn")?.addEventListener("click", async () => {
    const dump = await api.exportBackup();
    const blob = new Blob([JSON.stringify(dump, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `language-studio-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    toast("Бэкап скачан");
  });

  root.querySelector("#import-json-file")?.addEventListener("change", async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const parsed = JSON.parse(text);
      const res = await api.importBackup(parsed);
      toast(`Импортировано слов: ${res.imported_vocab}`);
      await refresh({ silent: true });
    } catch (err) {
      toast(`Ошибка импорта: ${err.message}`);
    }
  });

  // ---- iPhone Scriptable Widget & GitHub Gist Sync ----
  let previewMood = "";
  let previewSlotOffset = 0;

  const renderWidgetPreview = () => {
    const box = root.querySelector("#ios-widget-preview");
    if (!box) return;
    const uName = root.querySelector("#set-user-name")?.value?.trim() || s.user_name || "Павел";
    const bName = root.querySelector("#set-brand")?.value?.trim() || s.brand_name || "Pavlingo";
    const showArt = root.querySelector("#set-show-art")?.checked ?? (s.widget_show_art !== "false");
    const pres = computeWidgetPresentation({ ...widgetPayload, user_name: uName }, { forcedMood: previewMood, slotOffset: previewSlotOffset });
    box.className = `ios-widget-mock ${pres.mood}`;
    box.innerHTML = `
      <div class="ios-widget-body">
        <div class="ios-widget-left">
          <div style="display:flex; align-items:center; gap:8px; font-size:11.5px; font-weight:700; opacity:0.9;">
            <span>${escapeHtml(bName)}</span>
            <span style="color:${pres.streak > 0 ? "#FDE047" : "#CBD5E1"};">${pres.streak > 0 ? "🔥" : "💨"} ${pres.streak} дн. • ${pres.dailyDone}/${pres.dailyTarget}</span>
          </div>
          <div class="ios-widget-headline">${escapeHtml(pres.headline)}</div>
          <div class="ios-widget-bar">
            <div class="ios-widget-bar-fill" style="width:${Math.max(pres.dailyDone ? 6 : 0, pres.dailyPct)}%;"></div>
          </div>
          <div style="font-size:11px; opacity:0.84; margin-top:6px; font-weight:600;">
            ⏳ До цели: ${pres.hoursLeft} ч • ${pres.wordsLeft} слов • ${pres.topicsLeft} тем
          </div>
        </div>
        ${showArt ? `<img class="ios-widget-art" src="./widget-art/${escapeHtml(pres.artFile)}" alt="Status Icon" />` : ""}
      </div>
    `;
  };
  renderWidgetPreview();

  root.querySelectorAll("[data-wmood]").forEach((btn) => {
    btn.addEventListener("click", () => {
      previewMood = btn.getAttribute("data-wmood") || "";
      previewSlotOffset = 0;
      root.querySelectorAll("[data-wmood]").forEach((b) => b.classList.toggle("active", b === btn));
      renderWidgetPreview();
    });
  });

  root.querySelector("#next-widget-phrase-btn")?.addEventListener("click", () => {
    previewSlotOffset += 1;
    renderWidgetPreview();
  });

  const saveWidgetPrefs = async () => {
    const uName = root.querySelector("#set-user-name")?.value?.trim() || "Павел";
    const noSafari = root.querySelector("#set-no-safari")?.checked ? "true" : "false";
    const showArt = root.querySelector("#set-show-art")?.checked ? "true" : "false";
    await api.saveSettings({ user_name: uName, widget_no_safari: noSafari, widget_show_art: showArt });
    const freshPayload = await api.getWidgetPayload(lang);
    const pushBtn = root.querySelector("#push-scriptable-now-btn");
    if (pushBtn) pushBtn.setAttribute("href", buildScriptableSyncUrl(freshPayload));
    renderWidgetPreview();
  };
  root.querySelector("#set-user-name")?.addEventListener("input", renderWidgetPreview);
  root.querySelector("#set-user-name")?.addEventListener("change", saveWidgetPrefs);
  root.querySelector("#set-no-safari")?.addEventListener("change", saveWidgetPrefs);
  root.querySelector("#set-show-art")?.addEventListener("change", saveWidgetPrefs);

  const getFreshScriptableCode = () => {
    const gistToken = root.querySelector("#set-gist-token")?.value?.trim() || s.widget_gist_token || "";
    const gistId = root.querySelector("#set-gist-id")?.value?.trim() || s.widget_gist_id || "";
    const brandName = root.querySelector("#set-brand")?.value?.trim() || s.brand_name || "Pavlingo";
    const userName = root.querySelector("#set-user-name")?.value?.trim() || s.user_name || "Павел";
    const noSafariOnTap = root.querySelector("#set-no-safari")?.checked ?? (s.widget_no_safari !== "false");
    const showArt = root.querySelector("#set-show-art")?.checked ?? (s.widget_show_art !== "false");
    return generateScriptableCode({
      gistId,
      gistToken,
      localApiUrl: localWidgetApi,
      appUrl: publicAppUrl,
      brandName,
      userName,
      noSafariOnTap,
      showArt,
      samplePayload: { ...widgetPayload, user_name: userName },
    });
  };

  root.querySelector("#copy-widget-code-btn")?.addEventListener("click", async () => {
    await saveWidgetPrefs();
    const code = getFreshScriptableCode();
    try {
      await navigator.clipboard.writeText(code);
      toast("Новый код PavlingoWidget v2 скопирован! Вставьте его в Scriptable на iPhone.");
    } catch (_) {
      const ta = document.createElement("textarea");
      ta.value = code;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
      toast("Новый код виджета скопирован!");
    }
  });

  root.querySelector("#download-widget-code-btn")?.addEventListener("click", () => {
    const code = getFreshScriptableCode();
    const blob = new Blob([code], { type: "text/javascript;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "PavlingoWidget.js";
    a.click();
    URL.revokeObjectURL(url);
    toast("Файл PavlingoWidget.js скачан!");
  });

  root.querySelector("#gist-sync-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const statusEl = root.querySelector("#gist-sync-status");
    const token = root.querySelector("#set-gist-token").value.trim();
    const gistId = root.querySelector("#set-gist-id").value.trim();
    statusEl.textContent = "⏳ Выполняем двустороннюю синхронизацию с GitHub Gist...";
    statusEl.style.color = "var(--text-secondary)";
    try {
      await api.saveSettings({ widget_gist_token: token, widget_gist_id: gistId });
      if (!token) {
        statusEl.textContent = "Настройки Gist очищены.";
        return;
      }
      const res = await syncCloudAll(lang, { force: true });
      if (res.gist_id) root.querySelector("#set-gist-id").value = res.gist_id;
      statusEl.textContent = res.pulledChanges > 0
        ? `✅ Синхронизировано! Подтянуто обновлений: ${res.pulledChanges} · Gist ID: ${res.gist_id}`
        : `✅ Готово! Gist ID: ${res.gist_id} — прогресс и виджет синхронизированы.`;
      statusEl.style.color = "var(--green)";
      toast("☁️ Прогресс и виджет синхронизированы!");
      await refresh({ silent: true });
    } catch (err) {
      statusEl.textContent = `⚠️ Ошибка Gist: ${err.message}`;
      statusEl.style.color = "var(--red)";
    }
  });

  root.querySelector("#copy-sync-bundle-btn")?.addEventListener("click", async () => {
    const token = root.querySelector("#set-gist-token").value.trim();
    const gistId = root.querySelector("#set-gist-id").value.trim();
    if (!token || !gistId) {
      toast("Сначала подключите Gist и нажмите «Синхронизировать сейчас»");
      return;
    }
    const bundle = JSON.stringify({ pavlingo_sync: 1, token, gist_id: gistId });
    try {
      await navigator.clipboard.writeText(bundle);
      toast("📋 Связка скопирована! Откройте Pavlingo на 2-м устройстве → Настройки → «Вставить связку»");
    } catch (_) {
      window.prompt("Скопируйте эту связку и вставьте на втором устройстве:", bundle);
    }
  });

  root.querySelector("#paste-sync-bundle-btn")?.addEventListener("click", async () => {
    const statusEl = root.querySelector("#gist-sync-status");
    let raw = "";
    try { raw = await navigator.clipboard.readText(); } catch (_) {}
    if (!raw || !raw.includes("pavlingo_sync")) {
      raw = window.prompt("Вставьте связку, скопированную с первого устройства:") || "";
    }
    if (!raw.trim()) return;
    try {
      const parsed = JSON.parse(raw.trim());
      if (!parsed.token || !parsed.gist_id) throw new Error("Неверный формат связки");
      root.querySelector("#set-gist-token").value = parsed.token;
      root.querySelector("#set-gist-id").value = parsed.gist_id;
      statusEl.textContent = "⏳ Подключаем устройство и объединяем прогресс...";
      await api.saveSettings({ widget_gist_token: parsed.token, widget_gist_id: parsed.gist_id });
      const res = await syncCloudAll(lang, { force: true });
      statusEl.textContent = `✅ Устройство подключено! Подтянуто обновлений: ${res.pulledChanges || 0}.`;
      statusEl.style.color = "var(--green)";
      toast("☁️ Устройства связаны и синхронизированы!");
      await refresh();
    } catch (err) {
      toast(`Ошибка связки: ${err.message}`);
    }
  });

  if (params.focusSection === "widget") {
    setTimeout(() => {
      root.querySelector("#widget-studio-card")?.scrollIntoView({ behavior: "smooth", block: "start" });
    }, 100);
  }
}
