import { api } from "../api.js";

const SAMPLE_JKU_NOTES = `attention mechanism - механизм внимания в нейронных сетях
vanishing gradient - затухающий градиент
residual connection - остаточная связь (skip connection)
stochastic gradient descent - стохастический градиентный спуск
cross-entropy loss - функция потерь кросс-энтропии
computational complexity - вычислительная сложность
Bayesian inference - байесовский вывод
Skip connections help prevent vanishing gradients in very deep networks. - Остаточные связи помогают предотвратить затухание градиентов в очень глубоких сетях.
We evaluate the model using cross-entropy loss on the validation split. - Мы оцениваем модель с помощью функции потерь кросс-энтропии на валидационной выборке.`;

function fileToBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result || ""));
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

export function renderStudio(root, ctx) {
  const { data, navigate, toast, refresh } = ctx;
  const lang = data.language;
  const hasGemini = Boolean(data.settings.has_gemini_key && data.settings.ai_provider === "gemini");

  let loadedPdfBase64 = "";
  let loadedPdfName = "";
  let loadedPdfMeta = null;

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Загрузка конспектов и PDF лекций</h1>
        <p class="page-subtitle">Перетащите <strong>PDF-лекцию JKU</strong>, слайды или файл <code>.txt / .md / .csv</code> — приложение извлечёт текст и создаст урок, карточки SRS и тренажёр</p>
      </div>
      <span class="pill ${hasGemini ? "green" : "blue"}">${hasGemini ? "✦ Gemini AI + PDF Reader" : "⚡ Apple PDFKit + Парсер (+ Gemini в настройках)"}</span>
    </div>

    <div class="grid-dashboard">
      <form class="card form-stack" id="import-form">
        <!-- Apple-style Drag & Drop PDF / File Zone -->
        <div class="pdf-dropzone" id="pdf-dropzone">
          <input type="file" id="imp-file" accept=".pdf,.txt,.md,.csv,.tsv" hidden />
          <div style="font-size:28px; margin-bottom:6px;">📄</div>
          <div style="font-weight:700; font-size:15px;" id="dropzone-title">Перетащите PDF-конспект сюда или нажмите для выбора</div>
          <div style="font-size:12.5px; color:var(--text-secondary); margin-top:4px;">Поддерживаются PDF-лекции и слайды (до 25 МБ), а также .txt, .md, .csv</div>
        </div>

        <!-- PDF Status & Page Range Controls (shown when PDF loaded) -->
        <div id="pdf-info-bar" hidden style="padding:12px 14px; border-radius:14px; background:var(--accent-soft); border:1px solid var(--border-strong); display:flex; flex-direction:column; gap:10px;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
            <strong id="pdf-info-text" style="font-size:13.5px; color:var(--accent);"></strong>
            <button type="button" class="chip-btn" id="clear-pdf-btn">✕ Убрать PDF</button>
          </div>
          <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; font-size:13px;">
            <span style="color:var(--text-secondary);">Диапазон страниц:</span>
            <input type="number" id="pdf-from" min="1" value="1" style="width:68px; padding:5px 8px; border-radius:8px; border:1px solid var(--border-strong); background:var(--bg-elevated); color:var(--text-primary);" />
            <span>—</span>
            <input type="number" id="pdf-to" min="1" value="1" style="width:68px; padding:5px 8px; border-radius:8px; border:1px solid var(--border-strong); background:var(--bg-elevated); color:var(--text-primary);" />
            <button type="button" class="btn secondary sm" id="reextract-pdf-btn">Извлечь выбранные страницы</button>
          </div>
          <label style="display:flex; align-items:center; gap:7px; font-size:12.5px; color:var(--text-primary); cursor:pointer;">
            <input type="checkbox" id="pdf-multimodal-chk" ${hasGemini ? "checked" : "disabled"} />
            <span>✨ Отправить сам PDF в Gemini (читает формулы, графики и диаграммы на слайдах${hasGemini ? "" : " — нужен ключ Gemini в Настройках"})</span>
          </label>
        </div>

        <label class="field">
          <span>Название темы / предмета</span>
          <input type="text" id="imp-title" required placeholder="Например: JKU Deep Learning — Lecture 4: Transformers" />
        </label>

        <div class="form-row-2">
          <label class="field">
            <span>Раздел</span>
            <select id="imp-track">
              <option value="jku_ai">🎓 JKU AI (Университет)</option>
              <option value="grammar">⚡ Грамматика B2–C1</option>
              <option value="custom">✨ Мои материалы</option>
            </select>
          </label>
          <label class="field">
            <span>Уровень</span>
            <select id="imp-level">
              <option value="Uni" selected>Uni (Academic)</option>
              <option value="A2">A2</option>
              <option value="B1">B1</option>
              <option value="B2">B2</option>
              <option value="C1">C1</option>
            </select>
          </label>
        </div>

        <label class="field">
          <span>Извлечённый текст PDF / конспект / список слов</span>
          <textarea id="imp-notes" rows="10" placeholder="Загрузите PDF выше — текст появится здесь автоматически (его можно подредактировать), либо вставьте конспект вручную..."></textarea>
        </label>

        <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
          <button type="button" class="btn secondary sm" id="fill-sample-btn">Вставить пример JKU Deep Learning</button>
          <button type="submit" class="btn primary lg" id="imp-submit-btn">Создать тему и упражнения</button>
        </div>
      </form>

      <div style="display:flex; flex-direction:column; gap:16px;">
        <div class="card">
          <div class="section-title"><span>Работа с PDF-лекциями JKU</span></div>
          <div style="font-size:14px; color:var(--text-secondary); display:flex; flex-direction:column; gap:10px;">
            <div><strong>1. Нативное чтение PDF (Apple PDFKit):</strong> мгновенно извлекает текст из PDF-слайдов, LaTeX-конспектов и научных статей прямо на вашем Mac без сторонних сервисов.</div>
            <div><strong>2. Выбор диапазона страниц:</strong> если презентация на 80 слайдов — выберите, например, страницы <code>1–15</code>, чтобы сделать компактный и сфокусированный урок.</div>
            <div><strong>3. Сканы и формулы (с Gemini API):</strong> если PDF отсканирован картинками и текста мало, при подключённом Gemini API файл отправится напрямую в мультимодальный Gemini, который прочитает слайды и сгенерирует термины с переводом и тренажёр!</div>
            <div><strong>4. Списки «термин - перевод»:</strong> работают мгновенно даже полностью офлайн без AI-ключей.</div>
          </div>
        </div>
      </div>
    </div>
  `;

  const notesEl = root.querySelector("#imp-notes");
  const titleEl = root.querySelector("#imp-title");
  const fileInput = root.querySelector("#imp-file");
  const dropzone = root.querySelector("#pdf-dropzone");
  const pdfInfoBar = root.querySelector("#pdf-info-bar");
  const pdfInfoText = root.querySelector("#pdf-info-text");
  const pdfFromEl = root.querySelector("#pdf-from");
  const pdfToEl = root.querySelector("#pdf-to");

  async function extractCurrentPdf(pageFrom = 1, pageTo = 0) {
    if (!loadedPdfBase64) return;
    pdfInfoBar.hidden = false;
    pdfInfoText.textContent = `⏳ Извлекаем текст из «${loadedPdfName}»...`;
    try {
      const res = await api.extractPdf({
        pdf_base64: loadedPdfBase64,
        page_from: pageFrom,
        page_to: pageTo,
      });
      loadedPdfMeta = res;
      pdfFromEl.max = String(res.page_count);
      pdfToEl.max = String(res.page_count);
      pdfFromEl.value = String(res.extracted_from);
      pdfToEl.value = String(res.extracted_to);
      notesEl.value = res.text || "";

      if (res.is_likely_scan) {
        pdfInfoText.textContent = `📄 ${loadedPdfName} • ${res.page_count} стр. • Похоже на скан (${res.char_count} симв.) — ${hasGemini ? "Gemini прочитает PDF напрямую!" : "подключите Gemini API для чтения сканов"}`;
      } else {
        pdfInfoText.textContent = `✅ ${loadedPdfName} • стр. ${res.extracted_from}–${res.extracted_to} из ${res.page_count} • извлечено ${res.char_count.toLocaleString("ru-RU")} симв.`;
      }
      toast(`PDF прочитан (${res.page_count} стр.)`);
    } catch (err) {
      pdfInfoText.textContent = `⚠️ Ошибка чтения PDF: ${err.message}`;
      toast(`Ошибка PDF: ${err.message}`);
    }
  }

  async function handleFile(file) {
    if (!file) return;
    if (!titleEl.value.trim()) {
      titleEl.value = file.name.replace(/\.[^.]+$/, "").replace(/[_-]+/g, " ");
    }

    if (file.name.toLowerCase().endsWith(".pdf") || file.type === "application/pdf") {
      loadedPdfName = file.name;
      loadedPdfBase64 = await fileToBase64(file);
      await extractCurrentPdf(1, 0);
    } else {
      loadedPdfBase64 = "";
      loadedPdfName = "";
      pdfInfoBar.hidden = true;
      const reader = new FileReader();
      reader.onload = () => {
        const text = String(reader.result || "");
        if (text.startsWith("%PDF-")) {
          // Binary PDF without .pdf extension — route through PDF extractor!
          loadedPdfName = file.name;
          fileToBase64(file).then((b64) => {
            loadedPdfBase64 = b64;
            extractCurrentPdf(1, 0);
          });
          return;
        }
        notesEl.value = text;
        toast(`Файл «${file.name}» прочитан`);
      };
      reader.readAsText(file);
    }
  }

  dropzone.addEventListener("click", () => fileInput.click());
  dropzone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropzone.classList.add("dragover");
  });
  dropzone.addEventListener("dragleave", () => dropzone.classList.remove("dragover"));
  dropzone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    const file = e.dataTransfer?.files?.[0];
    if (file) handleFile(file);
  });

  fileInput.addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (file) handleFile(file);
  });

  root.querySelector("#reextract-pdf-btn").addEventListener("click", () => {
    const pf = Math.max(1, Number(pdfFromEl.value || 1));
    const pt = Math.max(pf, Number(pdfToEl.value || 0));
    extractCurrentPdf(pf, pt);
  });

  root.querySelector("#clear-pdf-btn").addEventListener("click", () => {
    loadedPdfBase64 = "";
    loadedPdfName = "";
    loadedPdfMeta = null;
    pdfInfoBar.hidden = true;
    fileInput.value = "";
  });

  root.querySelector("#fill-sample-btn").addEventListener("click", () => {
    titleEl.value = "JKU Deep Learning: Gradients & Attention";
    notesEl.value = SAMPLE_JKU_NOTES;
  });

  root.querySelector("#import-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    if (!notesEl.value.trim() && !loadedPdfBase64) {
      toast("Загрузите PDF или вставьте текст конспекта");
      return;
    }
    const btn = root.querySelector("#imp-submit-btn");
    btn.disabled = true;
    btn.textContent = hasGemini ? "Gemini генерирует урок..." : "Обработка материала...";
    try {
      const sendPdfToGemini = Boolean(loadedPdfBase64 && root.querySelector("#pdf-multimodal-chk")?.checked);
      const res = await api.importNotes({
        language_code: lang,
        title: titleEl.value.trim(),
        track: root.querySelector("#imp-track").value,
        level: root.querySelector("#imp-level").value,
        category: root.querySelector("#imp-track").value === "jku_ai" ? "JKU • PDF / Конспекты" : "Мои материалы",
        notes: notesEl.value,
        pdf_base64: sendPdfToGemini || loadedPdfMeta?.is_likely_scan ? loadedPdfBase64 : "",
      });
      toast(`Готово! Добавлено слов: ${res.vocab_added}, упражнений: ${res.exercises_added}`);
      await refresh({ silent: true });
      navigate("courses", { topicId: res.topic_id });
    } catch (err) {
      toast(`Ошибка: ${err.message}`);
      btn.disabled = false;
      btn.textContent = "Создать тему и упражнения";
    }
  });
}
