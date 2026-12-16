// Render Lucide (ISC) SVG icons to tinted transparent PNGs for the PIL pipeline.
const fs = require("fs");
const path = require("path");
const { Resvg } = require("@resvg/resvg-js");

const SRC = path.join(__dirname, "node_modules/lucide-static/icons");
const OUT = path.join(__dirname, "png");
fs.mkdirSync(OUT, { recursive: true });

// kind used in render scripts -> [lucide name, accent colour]
const MAP = {
  phone:    ["smartphone",      "#0E9594"],
  chat:     ["message-circle",  "#6E35AE"],
  eye:      ["eye",             "#E84A7F"],
  bars:     ["chart-column",    "#6E35AE"],
  bell:     ["bell",            "#F37324"],
  heart:    ["heart",           "#E84A7F"],
  clock:    ["clock",           "#E84A7F"],
  battery:  ["battery-medium",     "#F37324"],
  target:   ["target",          "#E84A7F"],
  trophy:   ["trophy",          "#F37324"],
  hands:    ["heart-handshake", "#E84A7F"],
  pulse:    ["heart-pulse",     "#0E9594"],
  mountain: ["mountain",        "#6E35AE"],
  spiral:   ["shell",           "#8A7FA3"],
  check:    ["check",           "#FFFFFF"],
};

for (const [kind, [name, color]] of Object.entries(MAP)) {
  let svg = fs.readFileSync(path.join(SRC, name + ".svg"), "utf8");
  svg = svg.replace(/currentColor/g, color);
  const png = new Resvg(svg, { fitTo: { mode: "width", value: 512 } }).render().asPng();
  fs.writeFileSync(path.join(OUT, kind + ".png"), png);
  console.log(kind, "<-", name, color);
}
fs.copyFileSync(path.join(__dirname, "node_modules/lucide-static/LICENSE"),
                path.join(__dirname, "LUCIDE-LICENSE.txt"));
console.log("done");
