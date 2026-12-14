/** Artwork DOM shared by interactive viewing and headless PNG composition. */
export function mountScene(container, scene, assetUrls, fontFamilies) {
    container.replaceChildren();
    Object.assign(container.style, {
        position: "relative",
        width: scene.width + "px",
        height: scene.height + "px",
        overflow: "hidden",
        background: "transparent",
        isolation: "isolate",
    });
    const nodes = new Map();
    for (const layer of scene.layers) {
        if (layer.visible === false)
            continue;
        const element = document.createElement(layer.kind === "image" ? "img" : "div");
        element.dataset.layerId = layer.id;
        Object.assign(element.style, {
            position: "absolute",
            left: layer.x + "px",
            top: layer.y + "px",
            width: layer.width + "px",
            height: layer.height + "px",
            boxSizing: "border-box",
            margin: "0",
            padding: "0",
        });
        if (layer.kind === "image") {
            const img = element;
            img.src = assetUrls[scene.assets[layer.asset]?.id] ?? "";
            img.alt = layer.name;
            img.draggable = false;
            img.style.objectFit = "fill";
        }
        else {
            element.textContent = layer.text;
            element.dir = layer.direction;
            element.lang = layer.lang;
            Object.assign(element.style, {
                fontFamily: layer.fontIds
                    .map((id) => JSON.stringify(fontFamilies[id]))
                    .join(","),
                fontSize: layer.fontSize + "px",
                lineHeight: String(layer.lineHeight),
                letterSpacing: layer.letterSpacing + "px",
                color: layer.color,
                textAlign: layer.align,
                whiteSpace: "pre-wrap",
                overflowWrap: "break-word",
                overflow: "hidden",
            });
        }
        container.append(element);
        nodes.set(layer.id, element);
    }
    return nodes;
}
