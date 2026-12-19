// Render open-source SVG icons to tinted transparent PNGs for the PIL pipeline.
// Which icon to use: stages/06-assets/VISUAL-ASSETS.md (sources) and stages/06-assets/ASSET-SELECTION.md (how to compare
// candidates). Compare candidates first with find_icons.js; this script only builds what was chosen.
// Keep the copied LICENSE files next to this script. Colours must be tokens from
// rules/DESIGN-SYSTEM.md (see "ألوان الأيقونات" for allowed surfaces); stroke from the same file.
// Setup: npm install (in this folder), then npm run build. png/ and node_modules/ are build
// output and are not committed.
// Sources (fetched from npm):
//   lucide    lucide-static        ISC   node_modules/lucide-static/icons/<name>.svg
//   tabler    @tabler/icons        MIT   node_modules/@tabler/icons/icons/outline/<name>.svg
//   phosphor  @phosphor-icons/core MIT   node_modules/@phosphor-icons/core/assets/<weight>/<name>.svg
//   heroicons heroicons            MIT   node_modules/heroicons/24/outline/<name>.svg
// What is built: every icon entry of ../../assets/registry.jsonl whose status is not "rejected"
// (fields: chosen.kind, chosen.source, chosen.name, chosen.color, chosen.stroke).
// Usage: node build_icons.js                                   -> rebuild every icon in the registry
//        node build_icons.js kind source name '#RRGGBB' [stroke] -> build one icon (then record it in the registry)
// stroke is in units of the 24 grid; leave it out to keep the library's own width.
// For Phosphor it picks the nearest weight (thin 0.75, light 1.125, regular 1.5, bold 2.25).
const fs = require("fs");
const path = require("path");
const { Resvg } = require("@resvg/resvg-js");
const { NM, LIBS, loadSvg, readRegistry, effectiveStroke } = require("./lib");

const OUT = path.join(__dirname, "png");
fs.mkdirSync(OUT, { recursive: true });

function render(kind, source, name, color, stroke) {
  if (!LIBS.includes(source)) throw new Error("unknown source: " + source);
  if (!/^#[0-9A-Fa-f]{6}$/.test(color)) throw new Error(kind + ": colour must be #RRGGBB, got " + color);
  const svg = loadSvg(source, name, color, stroke);
  const png = new Resvg(svg, { fitTo: { mode: "width", value: 512 } }).render().asPng();
  fs.writeFileSync(path.join(OUT, kind + ".png"), png);
  console.log(kind, "<-", source + "/" + name, color, "stroke", effectiveStroke(source, stroke));
}

if (process.argv.length >= 6) {
  const [, , kind, source, name, color, stroke] = process.argv;
  render(kind, source, name, color, stroke === undefined ? null : Number(stroke));
} else {
  const icons = readRegistry().filter((e) => e.type === "icon" && e.status !== "rejected" && e.chosen);
  if (!icons.length) console.log("no icon entries in assets/registry.jsonl");
  for (const e of icons) {
    const c = e.chosen;
    render(c.kind, c.source, c.name, c.color, c.stroke == null ? null : c.stroke);
  }
}

for (const [pkg, out] of [
  ["lucide-static/LICENSE", "LUCIDE-LICENSE.txt"],
  ["@tabler/icons/LICENSE", "TABLER-LICENSE.txt"],
  ["@phosphor-icons/core/LICENSE", "PHOSPHOR-LICENSE.txt"],
  ["heroicons/LICENSE", "HEROICONS-LICENSE.txt"],
]) {
  fs.copyFileSync(path.join(NM, pkg), path.join(__dirname, out));
}
console.log("done");
