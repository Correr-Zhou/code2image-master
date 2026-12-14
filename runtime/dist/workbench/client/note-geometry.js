const clamp = (value, min, max) => Math.max(min, Math.min(max, value));
export function moveNote(shape, dx, dy) {
    return { ...shape, x: clamp(shape.x + dx, 0, 1 - (shape.kind === "rect" ? shape.width : 0)), y: clamp(shape.y + dy, 0, 1 - (shape.kind === "rect" ? shape.height : 0)) };
}
export function resizeNote(shape, handle, dx, dy, minWidth, minHeight) {
    let left = shape.x, top = shape.y, right = shape.x + shape.width, bottom = shape.y + shape.height;
    if (handle.includes("w"))
        left = clamp(left + dx, 0, right - minWidth);
    if (handle.includes("e"))
        right = clamp(right + dx, left + minWidth, 1);
    if (handle.includes("n"))
        top = clamp(top + dy, 0, bottom - minHeight);
    if (handle.includes("s"))
        bottom = clamp(bottom + dy, top + minHeight, 1);
    return { kind: "rect", x: left, y: top, width: right - left, height: bottom - top };
}
