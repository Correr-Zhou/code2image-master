import { element, button } from './dom.js';
const normalize = (value) => /^#[\da-f]{6}$/i.test(value) ? value.toLowerCase()
    : /^#[\da-f]{3}$/i.test(value) ? '#' + [...value.slice(1)].map(c => c + c).join('').toLowerCase() : null;
function toHSV(hex) {
    const [r, g, b] = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255);
    const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min;
    const hue = !d ? 0 : max === r ? ((g - b) / d) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return { h: (hue * 60 + 360) % 360, s: max ? d / max : 0, v: max };
}
function toHex({ h, s, v }) {
    const c = v * s, x = c * (1 - Math.abs((h / 60) % 2 - 1)), m = v - c;
    const rgb = h < 60 ? [c, x, 0] : h < 120 ? [x, c, 0] : h < 180 ? [0, c, x] : h < 240 ? [0, x, c] : h < 300 ? [x, 0, c] : [c, 0, x];
    return '#' + rgb.map(n => Math.round((n + m) * 255).toString(16).padStart(2, '0')).join('');
}
export function colorControl(app, value, onChange, label) {
    let current = normalize(value) ?? '#243b4c', popup = null;
    const trigger = button('', () => popup?.matches(':popover-open') ? popup.hidePopover() : open(), 'color-control');
    const swatch = element('span', 'color-control-swatch'), text = element('span', 'color-control-value'), arrow = element('span', 'color-chevron');
    swatch.setAttribute('aria-hidden', 'true');
    arrow.setAttribute('aria-hidden', 'true');
    trigger.append(swatch, text, arrow);
    trigger.setAttribute('aria-haspopup', 'dialog');
    trigger.setAttribute('aria-expanded', 'false');
    const paintTrigger = () => { swatch.style.background = current; text.textContent = current.toUpperCase(); };
    paintTrigger();
    function open() {
        app.remember();
        let hsv = toHSV(current);
        const panel = element('div', 'color-popover');
        panel.setAttribute('popover', 'auto');
        panel.setAttribute('role', 'dialog');
        panel.setAttribute('aria-label', label);
        popup = panel;
        const heading = element('div', 'color-heading');
        const close = button('×', () => panel.hidePopover(), 'color-close');
        close.setAttribute('aria-label', app.t('close'));
        heading.append(element('strong', '', label), close);
        const plane = element('div', 'color-plane'), thumb = element('span', 'color-plane-thumb');
        plane.tabIndex = 0;
        plane.setAttribute('role', 'group');
        plane.setAttribute('aria-label', app.t('colorPlane'));
        plane.append(thumb);
        const hue = element('input', 'color-hue');
        hue.type = 'range';
        hue.min = '0';
        hue.max = '359';
        hue.step = '1';
        hue.setAttribute('aria-label', app.t('colorHue'));
        const row = element('div', 'color-hex-row'), sample = element('span', 'color-preview'), hex = element('input', 'color-hex');
        hex.type = 'text';
        hex.maxLength = 7;
        hex.spellcheck = false;
        hex.setAttribute('aria-label', 'HEX');
        row.append(sample, element('span', 'color-hex-label', 'HEX'), hex);
        const palette = element('div', 'color-palette');
        palette.setAttribute('role', 'group');
        palette.setAttribute('aria-label', app.t('colorPalette'));
        const colors = [...new Set([current, ...Object.values(app.values), ...app.edits.layers.filter(l => l.kind === 'text').map(l => l.color), '#ffffff', '#f3f5f8', '#315f97', '#243b4c', '#789587', '#c88a65'].map(v => normalize(String(v))).filter((color) => color !== null))].slice(0, 12);
        for (const color of colors) {
            const chip = button('', () => apply(color), 'color-chip');
            chip.style.background = color;
            chip.title = color.toUpperCase();
            chip.setAttribute('aria-label', color.toUpperCase());
            palette.append(chip);
        }
        const paint = () => {
            plane.style.backgroundColor = `hsl(${hsv.h} 100% 50%)`;
            thumb.style.left = hsv.s * 100 + '%';
            thumb.style.top = (1 - hsv.v) * 100 + '%';
            thumb.style.background = current;
            sample.style.background = current;
            hue.value = String(Math.round(hsv.h));
            hex.value = current.toUpperCase();
            hex.setCustomValidity('');
            paintTrigger();
        };
        const commitHSV = () => { current = toHex(hsv); paint(); onChange(current); };
        const apply = (color) => { const next = normalize(color); if (!next)
            return; current = next; hsv = toHSV(current); paint(); onChange(current); };
        const move = (event) => {
            const bounds = plane.getBoundingClientRect();
            hsv.s = Math.max(0, Math.min(1, (event.clientX - bounds.left) / bounds.width));
            hsv.v = 1 - Math.max(0, Math.min(1, (event.clientY - bounds.top) / bounds.height));
            commitHSV();
        };
        plane.onpointerdown = event => { if (event.button !== 0)
            return; event.preventDefault(); plane.focus(); plane.setPointerCapture(event.pointerId); move(event); };
        plane.onpointermove = event => { if (plane.hasPointerCapture(event.pointerId))
            move(event); };
        plane.onpointerup = event => { if (plane.hasPointerCapture(event.pointerId))
            plane.releasePointerCapture(event.pointerId); };
        plane.onkeydown = event => {
            const delta = event.shiftKey ? .1 : .01;
            if (event.key === 'ArrowLeft')
                hsv.s = Math.max(0, hsv.s - delta);
            else if (event.key === 'ArrowRight')
                hsv.s = Math.min(1, hsv.s + delta);
            else if (event.key === 'ArrowUp')
                hsv.v = Math.min(1, hsv.v + delta);
            else if (event.key === 'ArrowDown')
                hsv.v = Math.max(0, hsv.v - delta);
            else
                return;
            event.preventDefault();
            commitHSV();
        };
        hue.oninput = () => { hsv.h = Number(hue.value); commitHSV(); };
        const commitHex = () => { const next = normalize(hex.value.trim()); if (next)
            apply(next);
        else {
            hex.setCustomValidity(app.t('colorInvalid'));
            hex.reportValidity();
        } };
        hex.onchange = commitHex;
        hex.onkeydown = event => { if (event.key === 'Enter') {
            event.preventDefault();
            commitHex();
        } };
        panel.append(heading, plane, hue, row, palette);
        const position = () => {
            const box = trigger.getBoundingClientRect(), width = Math.min(256, innerWidth - 24);
            panel.style.width = width + 'px';
            const edge = Math.max(box.right, trigger.closest('.sidebar')?.getBoundingClientRect().right ?? box.right);
            const beside = edge + width + 24 <= innerWidth;
            panel.style.left = Math.max(12, Math.min(innerWidth - width - 12, beside ? edge + 12 : box.left)) + 'px';
            const height = panel.getBoundingClientRect().height;
            panel.style.top = Math.max(12, Math.min(innerHeight - height - 12, beside ? box.top : box.bottom + 8 <= innerHeight - height - 12 ? box.bottom + 8 : box.top - height - 8)) + 'px';
        };
        const observer = new MutationObserver(() => { if (!trigger.isConnected)
            panel.hidePopover(); });
        panel.addEventListener('toggle', event => {
            const opened = event.newState === 'open';
            trigger.setAttribute('aria-expanded', String(opened));
            if (opened)
                return;
            observer.disconnect();
            window.removeEventListener('resize', position);
            document.removeEventListener('scroll', position, true);
            if (popup === panel)
                popup = null;
            setTimeout(() => panel.remove(), 180);
        });
        document.body.append(panel);
        paint();
        panel.showPopover();
        position();
        observer.observe(document.getElementById('app'), { childList: true, subtree: true });
        window.addEventListener('resize', position);
        document.addEventListener('scroll', position, true);
        hex.focus({ preventScroll: true });
    }
    return trigger;
}
