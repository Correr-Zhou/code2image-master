// Independent e-chalk icon family; original client is preserved.
interface IconDefinition { d: string; filled: boolean; fill?: string; detail?: string; strokeWidth?: number; linecap?: string; linejoin?: string }
const definitions: Record<string, IconDefinition> = {"brand":{"d":"M4 4h16v16H4Z M7 15l4-6 6 6","filled":false},"image":{"d":"M3 4h18v16H3Z M6 7v10h12V7Z M7 15l4-5 5 7H7Z","filled":true},"undo":{"d":"M8 5 3 10l5 5 M3 10h10a7 7 0 0 1 7 7","filled":false},"redo":{"d":"m16 5 5 5-5 5 M21 10H11a7 7 0 0 0-7 7","filled":false},"select":{"d":"M5 3v18l5-6 8-3Z","filled":true},"text":{"d":"M4 4h16v4h-2V6h-5v13h3v2H8v-2h3V6H6v2H4Z","filled":true},"textAdd":{"d":"M3 4h13v3h-2V6h-4v13h3v2H5v-2h3V6H5v1H3Z M19 13h2v3h3v2h-3v3h-2v-3h-3v-2h3Z","filled":true},"point":{"d":"M12 2v5 M12 17v5 M2 12h5 M17 12h5 M9 9h6v6H9Z","filled":false},"rect":{"d":"M4 4h16v16H4Z M7 7v10h10V7Z","filled":true},"moon":{"d":"M20.985 12.486A9 9 0 1 1 11.51 3.012a7 7 0 0 0 9.475 9.474Z","filled":false},"sun":{"d":"M12 7a5 5 0 1 1-.01 0 M12 1v3 M12 20v3 M1 12h3 M20 12h3 M4 4l2 2 M18 18l2 2 M20 4l-2 2 M6 18l-2 2","filled":false},"export":{"d":"M12 15V3 M7 8l5-5 5 5 M4 14v7h16v-7","filled":false},"fit":{"d":"M3 9V3h6 M15 3h6v6 M21 15v6h-6 M9 21H3v-6","filled":false},"plus":{"d":"M12 5v14 M5 12h14","filled":false},"minus":{"d":"M5 12h14","filled":false},"triangleUp":{"d":"m6 15 6-7 6 7z","filled":true},"triangleDown":{"d":"m6 9 6 7 6-7z","filled":true},"saved":{"d":"M3 3h18v18H3Z M7 12l3 3 7-7","filled":false},"saving":{"d":"M21 12a9 9 0 1 1-9-9","filled":false},"warning":{"d":"M12 3 2 21h20z M12 9v5 M12 18h.01","filled":false},"refresh":{"d":"M20 10a8 8 0 0 0-14-4 L3 9 M3 4v5h5 M4 14a8 8 0 0 0 14 4l3-3 M21 20v-5h-5","filled":false},"close":{"d":"M5 4 12 11l7-7 1 1-7 7 7 7-1 1-7-7-7 7-1-1 7-7-7-7Z","filled":true},"edit":{"d":"M4 16.5V20h3.5L19 8.5 15.5 5 4 16.5Z M14 6.5l3.5 3.5 M16 4.5 17.5 3a1.4 1.4 0 0 1 2 0L21 4.5a1.4 1.4 0 0 1 0 2L19.5 8","filled":false},"trash":{"d":"M4 6h16 M9 6V3h6v3 M6 6l1 15h10l1-15 M10 10v7 M14 10v7","filled":false}};
definitions.copy = { d: "M8 8h12v13H8Z M16 8V3H3v13h5", filled: false };
definitions.grip = { d: "M8 5h.01 M16 5h.01 M8 12h.01 M16 12h.01 M8 19h.01 M16 19h.01", filled: false, strokeWidth: 3, linecap: "round" };
definitions.eye = { d: "M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z", filled: false, strokeWidth: 1.6, linecap: "round", linejoin: "round" };
definitions.eyeOff = { d: "M3 3l18 18 M9 5.5A11 11 0 0 1 12 5c6.5 0 10 7 10 7a16 16 0 0 1-3 3.8 M6 6.4A18 18 0 0 0 2 12s3.5 7 10 7a12 12 0 0 0 5-1.2 M9.3 10.6a3 3 0 0 0 4.1 4.1", filled: false, strokeWidth: 1.6, linecap: "round", linejoin: "round" };
definitions.rename = { d: "M12 5H6a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2v-6 M17 3l4 4-9 9-5 1 1-5 9-9Z M15 5l4 4", filled: false, strokeWidth: 1.6, linecap: "round", linejoin: "round" };
// The annotation dock uses one optical size and a light, rounded stroke family.
const toolStroke = { filled: false, strokeWidth: 1.7, linecap: "round", linejoin: "round" };
definitions.select = { ...toolStroke, d: "M5 3v18l5-6 8-3Z" };
definitions.textAdd = { ...toolStroke, d: "M4 7V5h12v2 M10 5v14 M6.5 19h7 M18.5 12v8 M14.5 16h8" };
definitions.point = { ...toolStroke, d: "M12 3v4 M12 17v4 M3 12h4 M17 12h4 M14.5 12a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Z", fill: "M14.5 12a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Z" };
definitions.rect = { ...toolStroke, d: "M7 4h10a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3Z M15 17l2-2", fill: "M7 4h10a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3Z" };
export function icon(name: string): SVGSVGElement {
      const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      svg.setAttribute('viewBox', '0 0 24 24'); svg.setAttribute('aria-hidden', 'true'); svg.classList.add('icon');
      const spec = definitions[name];
      const add = (d: string, fill: string, stroke: string, opacity = '1') => {
        const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('d', d);
        p.setAttribute('fill', fill); p.setAttribute('stroke', stroke); p.setAttribute('stroke-width', String(spec.strokeWidth ?? (name === 'point' ? '1.5' : '1.9')));
        p.setAttribute('stroke-linecap', spec.linecap ?? 'square'); p.setAttribute('stroke-linejoin', spec.linejoin ?? 'miter');
        p.setAttribute('fill-rule', 'evenodd'); p.setAttribute('opacity', opacity); svg.append(p);
      };
      if (spec.fill) add(spec.fill, 'currentColor', 'none', '.16');
      add(spec.d, spec.filled ? 'currentColor' : 'none', spec.filled ? 'none' : 'currentColor');
      if (spec.detail) add(spec.detail, 'none', 'var(--icon-detail, currentColor)');
      return svg;
    }
