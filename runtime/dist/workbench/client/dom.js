export function element(tag, className = "", text) {
    const node = document.createElement(tag);
    if (className)
        node.className = className;
    if (text !== undefined)
        node.textContent = text;
    return node;
}
export function button(label, action, className = "") {
    const node = element("button", className, label);
    node.type = "button";
    node.addEventListener("click", () => {
        void Promise.resolve(action()).catch(() => { });
    });
    return node;
}
export function field(label, input) {
    const node = element("label", "field"), caption = element("span", "", label);
    input.setAttribute("aria-label", label);
    node.append(caption, input);
    return node;
}
export function option(value, label) {
    const o = element("option", "", label);
    o.value = value;
    return o;
}
