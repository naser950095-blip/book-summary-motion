// Render open-source SVG icons to tinted transparent PNGs for the PIL pipeline.
// Which icon or image to use: docs/VISUAL-ASSETS.md (search all four sets below
// with no preferred set; assets that are not library icons are prepared outside
// this script). Keep the copied LICENSE files next to this script. Colours must
// be tokens from docs/DESIGN-SYSTEM.md (see "ألوان الأيقونات" for allowed surfaces).
// Setup: npm install (in this folder), then npm run build. png/ and
// node_modules/ are build output and are not committed.
// Sources (fetched from npm):
//   lucide    lucide-static        ISC   node_modules/lucide-static/icons/<name>.svg
//   tabler    @tabler/icons        MIT   node_modules/@tabler/icons/icons/outline/<name>.svg
//   phosphor  @phosphor-icons/core MIT   node_modules/@phosphor-icons/core/assets/regular/<name>.svg
//   heroicons heroicons            MIT   node_modules/heroicons/24/outline/<name>.svg
// Usage: node build_icons.js                 -> rebuild every icon in MAP
//        node build_icons.js kind source name '#RRGGBB' -> add one icon
const fs = require("fs");
const path = require("path");
const { Resvg } = require("@resvg/resvg-js");

const NM = path.join(__dirname, "node_modules");
const OUT = path.join(__dirname, "png");
fs.mkdirSync(OUT, { recursive: true });

const SOURCES = {
  lucide:    (n) => path.join(NM, "lucide-static/icons", n + ".svg"),
  tabler:    (n) => path.join(NM, "@tabler/icons/icons/outline", n + ".svg"),
  phosphor:  (n) => path.join(NM, "@phosphor-icons/core/assets/regular", n + ".svg"),
  heroicons: (n) => path.join(NM, "heroicons/24/outline", n + ".svg"),
};

// kind used in render scripts -> [source, icon name, accent colour]
const MAP = {
  phone:    ["lucide", "smartphone",      "#0E9594"],
  chat:     ["lucide", "message-circle",  "#6E35AE"],
  eye:      ["lucide", "eye",             "#E84A7F"],
  bars:     ["lucide", "chart-column",    "#6E35AE"],
  bell:     ["lucide", "bell",            "#F37324"],
  heart:    ["lucide", "heart",           "#E84A7F"],
  clock:    ["lucide", "clock",           "#E84A7F"],
  battery:  ["lucide", "battery-medium",  "#F37324"],
  target:   ["lucide", "target",          "#E84A7F"],
  trophy:   ["lucide", "trophy",          "#F37324"],
  hands:    ["lucide", "heart-handshake", "#E84A7F"],
  pulse:    ["lucide", "heart-pulse",     "#0E9594"],
  mountain: ["lucide", "mountain",        "#6E35AE"],
  spiral:   ["lucide", "shell",           "#8A7FA3"],
  check:    ["lucide", "check",           "#FFFFFF"],
};

function render(kind, source, name, color) {
  if (!SOURCES[source]) throw new Error("unknown source: " + source);
  let svg = fs.readFileSync(SOURCES[source](name), "utf8");
  svg = svg.replace(/currentColor/g, color);
  const png = new Resvg(svg, { fitTo: { mode: "width", value: 512 } }).render().asPng();
  fs.writeFileSync(path.join(OUT, kind + ".png"), png);
  console.log(kind, "<-", source + "/" + name, color);
}

if (process.argv.length === 6) {
  const [, , kind, source, name, color] = process.argv;
  render(kind, source, name, color);
} else {
  for (const [kind, [source, name, color]] of Object.entries(MAP)) {
    render(kind, source, name, color);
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
