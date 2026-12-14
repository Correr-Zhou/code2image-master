export function bindLayerOrder(app, list) {
    const rows = [...list.querySelectorAll("[data-layer-row]")];
    const clearMarkers = () => rows.forEach(row => row.classList.remove("drop-before", "drop-after", "is-dragging"));
    const focusHandle = (id) => app.panel.querySelector(`[data-layer-row="${CSS.escape(id)}"] .layer-drag`)?.focus({ preventScroll: true });
    for (const row of rows) {
        const id = row.dataset.layerRow;
        const handle = row.querySelector(".layer-drag");
        if (id === "base")
            continue;
        handle.onkeydown = event => {
            if (!["ArrowUp", "ArrowDown"].includes(event.key))
                return;
            event.preventDefault();
            event.stopPropagation();
            const index = rows.indexOf(row), above = event.key === "ArrowUp";
            const target = rows[index + (above ? -1 : 1)];
            if (target) {
                app.moveLayer(id, target.dataset.layerRow, above);
                focusHandle(id);
            }
        };
        handle.onpointerdown = event => {
            if (event.button !== 0 || !event.isPrimary || app.layerGesture || app.noteGesture)
                return;
            event.preventDefault();
            handle.setPointerCapture(event.pointerId);
            app.layerGesture = true;
            let moved = false, target, above = true;
            const motion = (next) => {
                if (!moved && Math.hypot(next.clientX - event.clientX, next.clientY - event.clientY) < 4)
                    return;
                moved = true;
                clearMarkers();
                row.classList.add("is-dragging");
                const bounds = list.getBoundingClientRect();
                if (next.clientX < bounds.left - 24 || next.clientX > bounds.right + 24) {
                    target = undefined;
                    return;
                }
                const panel = app.panel.getBoundingClientRect();
                if (next.clientY < panel.top + 24)
                    app.panel.scrollTop -= 12;
                if (next.clientY > panel.bottom - 24)
                    app.panel.scrollTop += 12;
                target = rows.find(candidate => next.clientY <= candidate.getBoundingClientRect().bottom) ?? rows.at(-1);
                if (!target || target === row) {
                    target = undefined;
                    return;
                }
                const box = target.getBoundingClientRect();
                above = target.dataset.layerRow === "base" || next.clientY < box.top + box.height / 2;
                target.classList.add(above ? "drop-before" : "drop-after");
            };
            const stop = (cancelled) => {
                handle.removeEventListener("pointermove", motion);
                handle.removeEventListener("pointerup", finish);
                handle.removeEventListener("pointercancel", cancel);
                handle.removeEventListener("lostpointercapture", cancel);
                window.removeEventListener("blur", cancel);
                window.removeEventListener("keydown", escape);
                if (handle.hasPointerCapture(event.pointerId))
                    handle.releasePointerCapture(event.pointerId);
                app.layerGesture = false;
                clearMarkers();
                if (!cancelled && moved && target)
                    app.moveLayer(id, target.dataset.layerRow, above);
                focusHandle(id);
            };
            const finish = () => stop(false), cancel = () => stop(true);
            const escape = (key) => { if (key.key === "Escape") {
                key.preventDefault();
                stop(true);
            } };
            handle.addEventListener("pointermove", motion);
            handle.addEventListener("pointerup", finish);
            handle.addEventListener("pointercancel", cancel);
            handle.addEventListener("lostpointercapture", cancel);
            window.addEventListener("blur", cancel);
            window.addEventListener("keydown", escape);
        };
    }
}
