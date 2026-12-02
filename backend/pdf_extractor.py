"""
Zero-dependency PDF text extractor.
Primary (macOS): Native Apple PDFKit via JXA (/usr/bin/osascript -l JavaScript) — handles LaTeX slides,
JKU lecture PDFs, compressed streams, CMap Unicode fonts, and per-page extraction.
Fallback (cross-platform): Pure-Python zlib stream parser for uncompressed/FlateDecode PDFs.
"""

import json
import os
import re
import subprocess
import tempfile
import zlib
from typing import Any, Dict, Optional

JXA_SCRIPT = r'''
ObjC.import("Foundation");
ObjC.import("PDFKit");

function run(argv) {
    var pdfPath = argv[0];
    var startPage = parseInt(argv[1] || "1", 10);
    var endPage = parseInt(argv[2] || "0", 10);

    var url = $.NSURL.fileURLWithPath(pdfPath);
    var doc = $.PDFDocument.alloc.initWithURL(url);
    if (!doc || doc.isNil()) {
        return JSON.stringify({ ok: false, error: "Не удалось открыть PDF-файл" });
    }

    var totalPages = Number(doc.pageCount);
    if (startPage < 1) startPage = 1;
    if (endPage <= 0 || endPage > totalPages) endPage = totalPages;
    if (startPage > endPage) startPage = endPage;

    var chunks = [];
    for (var i = startPage - 1; i < endPage; i++) {
        var page = doc.pageAtIndex(i);
        if (page && !page.isNil()) {
            var s = page.string;
            if (s && !s.isNil()) {
                var txt = ObjC.unwrap(s).trim();
                if (txt.length > 0) {
                    chunks.push("--- Слайд " + (i + 1) + " ---\n" + txt);
                }
            }
        }
    }

    return JSON.stringify({
        ok: true,
        engine: "macos_pdfkit",
        page_count: totalPages,
        extracted_from: startPage,
        extracted_to: endPage,
        text: chunks.join("\n\n")
    });
}
'''


def _extract_via_macos_pdfkit(pdf_path: str, page_from: int = 1, page_to: int = 0) -> Optional[Dict[str, Any]]:
    if not os.path.exists("/usr/bin/osascript"):
        return None
    try:
        proc = subprocess.run(
            ["/usr/bin/osascript", "-l", "JavaScript", "-", pdf_path, str(page_from), str(page_to)],
            input=JXA_SCRIPT,
            text=True,
            capture_output=True,
            timeout=25,
        )
        if proc.returncode != 0 or not proc.stdout.strip():
            return None
        parsed = json.loads(proc.stdout.strip())
        if parsed.get("ok"):
            return parsed
    except Exception:
        return None
    return None


def _extract_via_pure_python(raw_bytes: bytes) -> Dict[str, Any]:
    """Lightweight fallback PDF text extractor for simple/FlateDecode PDFs."""
    text_parts = []
    # Collect raw streams + decompressed streams
    streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw_bytes, flags=re.S)
    candidates = [raw_bytes]
    for st in streams:
        try:
            candidates.append(zlib.decompress(st))
        except Exception:
            candidates.append(st)

    for chunk in candidates:
        for bt in re.findall(rb"BT(.*?)ET", chunk, flags=re.S):
            for lit in re.findall(rb"\(([^()]*)\)", bt):
                try:
                    decoded = lit.decode("utf-8", errors="ignore")
                    decoded = decoded.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
                    if decoded.strip():
                        text_parts.append(decoded)
                except Exception:
                    pass

    page_count = max(1, len(re.findall(rb"/Type\s*/Page\b", raw_bytes)))
    cleaned = re.sub(r"\s+", " ", " ".join(text_parts)).strip()
    return {
        "ok": True,
        "engine": "python_fallback",
        "page_count": page_count,
        "extracted_from": 1,
        "extracted_to": page_count,
        "text": cleaned,
    }


def _clean_extracted_text(text: str) -> str:
    # Normalize line breaks, fix hyphenation, and remove noisy slide footers
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"-\n([a-zäöüß])", r"\1", text)
    lines = []
    for raw_ln in text.split("\n"):
        ln = raw_ln.strip()
        # Skip standalone slide numbers or repeated university footer lines
        if re.fullmatch(r"\d{1,3}", ln):
            continue
        if ln.upper() in ("JKU", "JOHANNES KEPLER", "UNIVERSITY LINZ", "JOHANNES KEPLER UNIVERSITY LINZ"):
            continue
        lines.append(ln)
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_pdf_bytes(raw_bytes: bytes, page_from: int = 1, page_to: int = 0) -> Dict[str, Any]:
    if not raw_bytes or not raw_bytes[:10].lstrip().startswith(b"%PDF"):
        return {"ok": False, "error": "Файл не является корректным PDF-документом"}

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
        tf.write(raw_bytes)
        tmp_path = tf.name

    try:
        res = _extract_via_macos_pdfkit(tmp_path, page_from=page_from, page_to=page_to)
        if not res:
            res = _extract_via_pure_python(raw_bytes)
        res["text"] = _clean_extracted_text(res.get("text", ""))
        res["char_count"] = len(res["text"])
        res["is_likely_scan"] = res["char_count"] < 60
        return res
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass
