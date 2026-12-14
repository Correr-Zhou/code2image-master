const easing = "cubic-bezier(.22, 1, .36, 1)";
export const reducedMotion = () => matchMedia("(prefers-reduced-motion: reduce)").matches;

export function updateSegment(group: HTMLElement) {
    if (!group?.isConnected) return;
    const active = group.querySelector("button.active");
    if (!active) return;
    const bounds = group.getBoundingClientRect(), box = active.getBoundingClientRect();
    const indicator = group.querySelector<HTMLElement>(".segment-indicator")!;
    indicator.style.width = box.width + "px";
    indicator.style.height = box.height + "px";
    indicator.style.transform = `translate3d(${box.left - bounds.left - group.clientLeft}px, ${box.top - bounds.top - group.clientTop}px, 0)`;
}

export function bindSegment(group: HTMLElement) {
    const indicator = document.createElement("span");
    indicator.className = "segment-indicator";
    indicator.setAttribute("aria-hidden", "true");
    group.prepend(indicator);
    group.classList.add("segmented");
    updateSegment(group);
    requestAnimationFrame(() => {
        updateSegment(group);
        group.classList.add("segment-ready");
    });
    const observer = new ResizeObserver(() => updateSegment(group));
    observer.observe(group);
    return () => observer.disconnect();
}

export function reveal(node: HTMLElement) {
    node.getAnimations().forEach(animation => animation.cancel());
    if (!reducedMotion()) node.animate([
        { opacity: .6, transform: "translateY(4px)" },
        { opacity: 1, transform: "translateY(0)" },
    ], { duration: 180, easing });
}

export function showDialog(dialog: HTMLDialogElement) {
    dialog.showModal();
    if (!reducedMotion()) dialog.animate([
        { opacity: 0, transform: "translateY(10px) scale(.975)" },
        { opacity: 1, transform: "translateY(0) scale(1)" },
    ], { duration: 220, easing });
}

export async function dismissDialog(dialog: HTMLDialogElement) {
    if (dialog.classList.contains("is-closing")) return;
    dialog.classList.add("is-closing");
    dialog.getAnimations().forEach(animation => animation.cancel());
    if (!reducedMotion()) await dialog.animate([
        { opacity: 1, transform: "translateY(0) scale(1)" },
        { opacity: 0, transform: "translateY(6px) scale(.985)" },
    ], { duration: 140, easing: "cubic-bezier(.4, 0, 1, 1)", fill: "forwards" }).finished.catch(() => {});
    dialog.close();
    dialog.remove();
}
