// Shared helpers for build_icons.js and find_icons.js.
// Selection method: stages/06-assets/ASSET-SELECTION.md. Source policy: stages/06-assets/VISUAL-ASSETS.md.
// Stroke value: rules/DESIGN-SYSTEM.md ("سُمك خط الأيقونات").
const fs = require("fs");
const path = require("path");

const NM = path.join(__dirname, "node_modules");
const REGISTRY = path.join(__dirname, "..", "..", "assets", "registry.jsonl");
const LIBS = ["lucide", "tabler", "phosphor", "heroicons"];
const LICENSES = { lucide: "ISC", tabler: "MIT", phosphor: "MIT", heroicons: "MIT" };

// Stroke widths of the outline sets, in units of a 24-unit grid.
// Lucide, Tabler and Heroicons draw with SVG strokes, so their width can be set.
// Phosphor draws filled outlines; its width is chosen by picking the nearest weight.
const DEFAULT_STROKE = { lucide: 2, tabler: 2, heroicons: 1.5 };
const PHOSPHOR_WEIGHTS = { thin: 0.75, light: 1.125, regular: 1.5, bold: 2.25 }; // 8, 12, 16, 24 on 256

function phosphorWeight(stroke) {
  if (stroke == null) return "regular";
  let best = "regular";
  for (const [w, v] of Object.entries(PHOSPHOR_WEIGHTS)) {
    if (Math.abs(v - stroke) < Math.abs(PHOSPHOR_WEIGHTS[best] - stroke)) best = w;
  }
  return best;
}

function svgPath(source, name, stroke) {
  switch (source) {
    case "lucide": return path.join(NM, "lucide-static/icons", name + ".svg");
    case "tabler": return path.join(NM, "@tabler/icons/icons/outline", name + ".svg");
    case "phosphor": {
      // Files of the other weights carry the weight as a suffix: assets/bold/clock-bold.svg
      const w = phosphorWeight(stroke);
      return path.join(NM, "@phosphor-icons/core/assets", w, name + (w === "regular" ? "" : "-" + w) + ".svg");
    }
    case "heroicons": return path.join(NM, "heroicons/24/outline", name + ".svg");
    default: throw new Error("unknown source: " + source + " (allowed: " + LIBS.join(", ") + ")");
  }
}

// Effective stroke on the 24 grid after normalisation (what the eye compares across sets).
function effectiveStroke(source, stroke) {
  if (source === "phosphor") return PHOSPHOR_WEIGHTS[phosphorWeight(stroke)];
  return stroke == null ? DEFAULT_STROKE[source] : stroke;
}

// Read an icon, tint it and (for stroke sets) set its stroke width.
// stroke == null keeps the library's own width, so old builds stay pixel-identical.
function loadSvg(source, name, color, stroke) {
  let svg = fs.readFileSync(svgPath(source, name, stroke), "utf8");
  svg = svg.replace(/<!--[\s\S]*?-->/g, "").replace(/currentColor/g, color);
  if (stroke != null && source !== "phosphor") {
    svg = svg.replace(/stroke-width="[^"]*"/g, 'stroke-width="' + stroke + '"');
  }
  return svg.trim();
}

// Split a library SVG into its root attributes and inner markup, for nesting in a sheet.
function splitSvg(svg) {
  const m = svg.match(/<svg([^>]*)>([\s\S]*)<\/svg>/);
  if (!m) throw new Error("not an svg");
  const attrs = {};
  for (const a of m[1].matchAll(/([\w:-]+)="([^"]*)"/g)) attrs[a[1]] = a[2];
  return { attrs, inner: m[2] };
}

// Registry: one JSON object per line (assets/README.md).
function readRegistry(file = REGISTRY) {
  if (!fs.existsSync(file)) return [];
  return fs.readFileSync(file, "utf8").split("\n").map((l, i) => [l.trim(), i + 1])
    .filter(([l]) => l && !l.startsWith("//"))
    .map(([l, n]) => { try { return JSON.parse(l); } catch (e) { throw new Error("registry line " + n + ": " + e.message); } });
}

module.exports = {
  NM, REGISTRY, LIBS, LICENSES, DEFAULT_STROKE, PHOSPHOR_WEIGHTS,
  phosphorWeight, svgPath, effectiveStroke, loadSvg, splitSvg, readRegistry,
};
