/**
 * Touch & Mouse Pointer-Events Drag-and-Drop for Word Builder ("Собери фразу").
 * Works seamlessly on iPhone iOS Safari (where HTML5 drag-and-drop does not work) and macOS desktop:
 * - Short tap on pool tile -> appends word to answer zone
 * - Short tap on selected tile -> returns word to pool
 * - Drag pool tile -> drop into ANY position (start / middle / end) inside answer zone
 * - Drag selected tile -> reorder anywhere inside answer zone, or drag outside to remove
 */

const DRAG_THRESHOLD = 9; // px before tap becomes drag

function findInsertIndex(zoneEl, clientX, clientY, ignoreIndex = -1) {
  const tiles = Array.from(zoneEl.querySelectorAll(".word-tile")).filter(
    (el) => Number(el.dataset.selIdx) !== ignoreIndex
  );
  if (!tiles.length) return 0;

  // Group tiles into visual rows based on vertical midpoint
  const rows = [];
  for (const el of tiles) {
    const r = el.getBoundingClientRect();
    const midY = r.top + r.height / 2;
    const selIdx = Number(el.dataset.selIdx);
    let row = rows.find((rw) => Math.abs(rw.midY - midY) < 22);
    if (!row) {
      row = { midY, items: [] };
      rows.push(row);
    }
    row.items.push({ el, rect: r, selIdx });
  }
  rows.sort((a, b) => a.midY - b.midY);

  // Pick row closest to finger Y
  let bestRow = rows[0];
  let bestDist = Infinity;
  for (const row of rows) {
    const d = Math.abs(clientY - row.midY);
    if (d < bestDist) {
      bestDist = d;
      bestRow = row;
    }
  }

  bestRow.items.sort((a, b) => a.rect.left - b.rect.left);
  for (const item of bestRow.items) {
    const midX = item.rect.left + item.rect.width / 2;
    if (clientX < midX) {
      return item.selIdx;
    }
  }
  // After the last tile in the chosen row
  return bestRow.items[bestRow.items.length - 1].selIdx + 1;
}

export function attachWordBuilderDnD({
  root,
  zoneSelector,
  poolSelector,
  getSelected,
  getPool,
  isLocked,
  onChange,
}) {
  const zoneEl = root.querySelector(zoneSelector);
  const poolEl = root.querySelector(poolSelector);
  if (!zoneEl || !poolEl || isLocked()) return;

  let activeDrag = null;

  function clearDropIndicator() {
    zoneEl.querySelectorAll(".drop-caret").forEach((c) => c.remove());
    zoneEl.classList.remove("drag-over");
  }

  function showDropIndicator(insertIdx) {
    clearDropIndicator();
    zoneEl.classList.add("drag-over");
    const caret = document.createElement("span");
    caret.className = "drop-caret";
    const children = Array.from(zoneEl.querySelectorAll(".word-tile"));
    const targetChild = children.find((el) => Number(el.dataset.selIdx) === insertIdx);
    if (targetChild) {
      zoneEl.insertBefore(caret, targetChild);
    } else {
      zoneEl.appendChild(caret);
    }
  }

  function startPointer(e, source, tileObj, origSelIdx) {
    if (isLocked()) return;
    if (e.button !== undefined && e.button !== 0) return;

    const tileEl = e.currentTarget;
    if (tileEl.classList.contains("used") || tileEl.disabled) return;

    const rect = tileEl.getBoundingClientRect();
    const state = {
      pointerId: e.pointerId,
      source, // "pool" | "selected"
      tileObj,
      origSelIdx,
      tileEl,
      startX: e.clientX,
      startY: e.clientY,
      offsetX: e.clientX - rect.left,
      offsetY: e.clientY - rect.top,
      isDragging: false,
      ghost: null,
      insertIdx: -1,
      overZone: false,
    };
    activeDrag = state;

    const onMove = (ev) => {
      if (!activeDrag || ev.pointerId !== activeDrag.pointerId) return;
      const dx = ev.clientX - activeDrag.startX;
      const dy = ev.clientY - activeDrag.startY;

      if (!activeDrag.isDragging && Math.hypot(dx, dy) >= DRAG_THRESHOLD) {
        activeDrag.isDragging = true;
        const ghost = document.createElement("div");
        ghost.className = "word-tile-ghost";
        ghost.textContent = activeDrag.tileObj.w;
        ghost.style.left = `${ev.clientX - activeDrag.offsetX}px`;
        ghost.style.top = `${ev.clientY - activeDrag.offsetY - 14}px`;
        document.body.appendChild(ghost);
        activeDrag.ghost = ghost;
        activeDrag.tileEl.classList.add("dragging-source");
      }

      if (activeDrag.isDragging) {
        ev.preventDefault();
        activeDrag.ghost.style.left = `${ev.clientX - activeDrag.offsetX}px`;
        activeDrag.ghost.style.top = `${ev.clientY - activeDrag.offsetY - 14}px`;

        const zr = zoneEl.getBoundingClientRect();
        const pad = 28;
        const over =
          ev.clientX >= zr.left - pad &&
          ev.clientX <= zr.right + pad &&
          ev.clientY >= zr.top - pad &&
          ev.clientY <= zr.bottom + pad;
        activeDrag.overZone = over;

        if (over) {
          const idx = findInsertIndex(
            zoneEl,
            ev.clientX,
            ev.clientY,
            activeDrag.source === "selected" ? activeDrag.origSelIdx : -1
          );
          activeDrag.insertIdx = idx;
          showDropIndicator(idx);
        } else {
          activeDrag.insertIdx = -1;
          clearDropIndicator();
        }
      }
    };

    const finish = (ev, cancelled = false) => {
      if (!activeDrag || ev.pointerId !== activeDrag.pointerId) return;
      window.removeEventListener("pointermove", onMove);
      window.removeEventListener("pointerup", onUp);
      window.removeEventListener("pointercancel", onCancel);

      const d = activeDrag;
      activeDrag = null;
      clearDropIndicator();
      if (d.ghost) d.ghost.remove();
      d.tileEl.classList.remove("dragging-source");

      if (cancelled) return;

      const selected = getSelected();

      if (!d.isDragging) {
        // Regular quick tap!
        if (d.source === "pool") {
          if (!selected.some((s) => s.id === d.tileObj.id)) {
            selected.push(d.tileObj);
            onChange();
          }
        } else if (d.source === "selected") {
          selected.splice(d.origSelIdx, 1);
          onChange();
        }
        return;
      }

      // Dropped after drag
      if (d.source === "pool") {
        if (d.overZone && !selected.some((s) => s.id === d.tileObj.id)) {
          const idx = Math.max(0, Math.min(selected.length, d.insertIdx));
          selected.splice(idx, 0, d.tileObj);
          onChange();
        }
      } else if (d.source === "selected") {
        if (d.overZone) {
          let targetIdx = Math.max(0, Math.min(selected.length, d.insertIdx));
          const [moved] = selected.splice(d.origSelIdx, 1);
          if (targetIdx > d.origSelIdx) targetIdx -= 1;
          selected.splice(Math.max(0, Math.min(selected.length, targetIdx)), 0, moved);
          onChange();
        } else {
          // Dragged out of answer zone -> return to pool
          selected.splice(d.origSelIdx, 1);
          onChange();
        }
      }
    };

    const onUp = (ev) => finish(ev, false);
    const onCancel = (ev) => finish(ev, true);

    window.addEventListener("pointermove", onMove, { passive: false });
    window.addEventListener("pointerup", onUp);
    window.addEventListener("pointercancel", onCancel);
  }

  // Bind selected tiles in answer zone
  const selected = getSelected();
  zoneEl.querySelectorAll(".word-tile[data-sel-idx]").forEach((el) => {
    const idx = Number(el.dataset.selIdx);
    const tileObj = selected[idx];
    if (!tileObj) return;
    el.addEventListener("pointerdown", (e) => startPointer(e, "selected", tileObj, idx));
  });

  // Bind pool tiles
  const pool = getPool();
  poolEl.querySelectorAll(".word-tile[data-pool-id]").forEach((el) => {
    const tid = Number(el.dataset.poolId);
    const tileObj = pool.find((x) => x.id === tid);
    if (!tileObj) return;
    el.addEventListener("pointerdown", (e) => startPointer(e, "pool", tileObj, -1));
  });
}
