// Find icon candidates in all four libraries at once and preview them side by side.
// Method and criteria: stages/06-assets/ASSET-SELECTION.md. Source policy: stages/06-assets/VISUAL-ASSETS.md.
//
// The ranking below measures how well an icon's NAME and TAGS match the search terms, not its
// quality. It only decides which candidates reach the sheet; the choice is made by looking at the
// sheet against the criteria in stages/06-assets/ASSET-SELECTION.md §5.
//
// Brand icons (Tabler "Brand" category, Phosphor "brands" category or "-logo" names) are never
// offered: an element must not carry a logo (stages/06-assets/VISUAL-ASSETS.md §2).
//
// Setup: npm install (in this folder). Output goes to candidates/<slug>/ (not committed).
// Usage:
//   node find_icons.js --q "time,clock,deadline,hourglass"            list + sheet
//     --size 120            on-screen size in px at 1080p (default 120)
//     --surface hub_dark    design-system surface token or #RRGGBB (default hub_dark)
//     --alt daylight_cream  optional second surface row
//     --color '#F6C927'     icon colour (default ink_light on dark, ink_dark on light)
//     --stroke 2            stroke on the 24 grid (default 2, rules/DESIGN-SYSTEM.md)
//     --per-lib 3           candidates kept from each library (default 3)
//     --with "lucide:bell,tabler:heart"   icons already in the frame, drawn beside each candidate
//     --list                print the table only, no sheet (needs no renderer)
const fs = require("fs");
const path = require("path");
const { NM, LIBS, LICENSES, loadSvg, splitSvg, effectiveStroke } = require("./lib");

const SURFACES = {
  hub_dark: "#0F071C", night_alert_grid: "#240814", daylight_cream: "#F2DEC8",
  deep_metaphor_navy: "#0C1E3E", card_white: "#FFFFFF",
};
const INK_LIGHT = "#FFFDF9", INK_DARK = "#1C1421";

function args(argv) {
  const o = { size: 120, surface: "hub_dark", stroke: 2, perLib: 3, with: "", list: false };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i], v = argv[i + 1];
    if (k === "--list") { o.list = true; continue; }
    if (!k.startsWith("--") || v === undefined) throw new Error("bad argument: " + k);
    const key = k.slice(2).replace(/-(\w)/g, (_, c) => c.toUpperCase());
    o[key] = ["size", "stroke", "perLib"].includes(key) ? Number(v) : v;
    i++;
  }
  if (!o.q) throw new Error('give search terms: --q "term1,term2"');
  o.terms = o.q.split(",").map((t) => t.trim().toLowerCase()).filter(Boolean);
  return o;
}

function hex(token) {
  if (/^#[0-9A-Fa-f]{6}$/.test(token)) return token;
  if (SURFACES[token]) return SURFACES[token];
  throw new Error("unknown surface " + token + " (tokens: " + Object.keys(SURFACES).join(", ") + ")");
}

function isLight(h) {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  return 0.299 * r + 0.587 * g + 0.114 * b > 140;
}

function names(dir) {
  return fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith(".svg")).map((f) => f.slice(0, -4)) : [];
}

// One list per library: { lib, name, tags[], category, brand }
function catalogue() {
  const out = [];
  const lucTags = (() => { try { return JSON.parse(fs.readFileSync(path.join(NM, "lucide-static/tags.json"), "utf8")); } catch { return {}; } })();
  for (const n of names(path.join(NM, "lucide-static/icons"))) out.push({ lib: "lucide", name: n, tags: lucTags[n] || [], category: "" });

  let tab = {};
  try { tab = JSON.parse(fs.readFileSync(path.join(NM, "@tabler/icons/icons.json"), "utf8")); } catch {}
  for (const n of names(path.join(NM, "@tabler/icons/icons/outline"))) {
    const m = tab[n] || {};
    out.push({ lib: "tabler", name: n, tags: m.tags || [], category: m.category || "",
      brand: m.category === "Brand" || n.startsWith("brand-") });
  }

  let pho = [];
  try { pho = require(path.join(NM, "@phosphor-icons/core")).icons || []; } catch {}
  const phoMeta = Object.fromEntries(pho.map((i) => [i.name, i]));
  for (const n of names(path.join(NM, "@phosphor-icons/core/assets/regular"))) {
    const m = phoMeta[n] || {};
    const cats = (m.categories || []).map(String);
    out.push({ lib: "phosphor", name: n, tags: m.tags || [], category: cats.join(" "),
      brand: cats.includes("brands") || n.endsWith("-logo") });
  }

  for (const n of names(path.join(NM, "heroicons/24/outline"))) out.push({ lib: "heroicons", name: n, tags: [], category: "" });
  return out;
}

function scoreTerm(t, icon) {
  const tn = t.replace(/\s+/g, "-");
  const tokens = icon.name.split("-");
  let s = 0;
  if (icon.name === tn) s += 100;
  else if (tokens.includes(t) || icon.name.startsWith(tn + "-")) s += 60;
  else if (icon.name.includes(tn)) s += 30;
  const tags = icon.tags.map((x) => String(x).toLowerCase());
  if (tags.includes(t)) s += 40;
  else if (tags.some((x) => x.split(/[\s-]+/).includes(t))) s += 20;
  if (icon.category && icon.category.toLowerCase().split(/[\s&]+/).includes(t)) s += 10;
  return s;
}

function rank(o) {
  const all = catalogue().filter((i) => !i.brand);
  const found = {};
  for (const lib of LIBS) found[lib] = 0;
  const scored = all.map((i) => {
    const per = o.terms.map((t) => scoreTerm(t, i));
    return { ...i, score: per.reduce((a, b) => a + b, 0), matched: o.terms.filter((_, k) => per[k] > 0) };
  }).filter((i) => i.score > 0);
  scored.sort((a, b) => b.score - a.score || a.name.length - b.name.length);
  const kept = [];
  for (const lib of LIBS) {
    const inLib = scored.filter((i) => i.lib === lib);
    found[lib] = inLib.length;
    kept.push(...inLib.slice(0, o.perLib));
  }
  kept.sort((a, b) => b.score - a.score);   // no library order: strongest match first
  return { kept, found, total: all.length };
}

function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

function nested(lib, name, color, stroke, x, y, size, extra = "") {
  const { attrs, inner } = splitSvg(loadSvg(lib, name, color, stroke));
  const keep = ["viewBox", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"]
    .filter((k) => attrs[k] !== undefined).map((k) => `${k}="${attrs[k]}"`).join(" ");
  return `<svg x="${x}" y="${y}" width="${size}" height="${size}" ${keep} ${extra}>${inner}</svg>`;
}

function sheet(o, kept) {
  const S = o.size, small = Math.round(S / 2), pad = 24;
  const bg = hex(o.surface), alt = o.alt ? hex(o.alt) : null;
  const color = o.color || (isLight(bg) ? INK_DARK : INK_LIGHT);
  const altColor = o.color || (alt && isLight(alt) ? INK_DARK : INK_LIGHT);
  const textC = isLight(bg) ? INK_DARK : INK_LIGHT;
  const neigh = o.with ? o.with.split(",").map((s) => s.trim().split(":")) : [];
  const colW = Math.max(220, S * (neigh.length ? neigh.length + 1 : 1) + pad * 2);
  const rows = [["at size", S], ["squint", S], ["half size", small]];
  if (neigh.length) rows.push(["in frame", S]);
  if (alt) rows.push(["alt surface", S]);
  const rowH = rows.map(([, h]) => h + pad);
  const labelH = 52, cols = Math.min(6, kept.length), gridRows = Math.ceil(kept.length / cols);
  const blockH = rowH.reduce((a, b) => a + b, 0) + labelH;
  const W = cols * colW + 140, H = 70 + gridRows * (blockH + pad);
  let out = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`;
  out += `<defs><filter id="squint" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${(S / 24).toFixed(1)}"/></filter></defs>`;
  out += `<rect width="${W}" height="${H}" fill="${bg}"/>`;
  out += `<text x="20" y="40" font-family="sans-serif" font-size="22" fill="${textC}">${esc(o.terms.join(", "))} | ${S}px | ${esc(o.surface)} | stroke ${o.stroke} | ${color}</text>`;
  kept.forEach((c, i) => {
    const gx = 140 + (i % cols) * colW, gy = 70 + Math.floor(i / cols) * (blockH + pad);
    let y = gy;
    rows.forEach(([label, h], r) => {
      if (i % cols === 0) out += `<text x="20" y="${y + h / 2 + 6}" font-family="sans-serif" font-size="16" fill="${textC}" opacity="0.7">${label}</text>`;
      const cx = gx + (colW - h) / 2;
      if (label === "squint") out += `<g filter="url(#squint)">${nested(c.lib, c.name, color, o.stroke, cx, y, h)}</g>`;
      else if (label === "in frame") {
        const n = neigh.length + 1, start = gx + (colW - n * S) / 2;
        const mid = Math.floor(n / 2);
        let k = 0;
        for (let j = 0; j < n; j++) {
          const x = start + j * S;
          if (j === mid) out += nested(c.lib, c.name, color, o.stroke, x, y, S);
          else { const [l, nm] = neigh[k++]; out += nested(l, nm, color, o.stroke, x, y, S, 'opacity="0.85"'); }
        }
      } else if (label === "alt surface") {
        out += `<rect x="${gx + 8}" y="${y - 6}" width="${colW - 16}" height="${h + 12}" rx="10" fill="${alt}"/>`;
        out += nested(c.lib, c.name, altColor, o.stroke, cx, y, h);
      } else out += nested(c.lib, c.name, color, o.stroke, cx, y, h);
      y += h + pad;
    });
    out += `<text x="${gx + colW / 2}" y="${y + 4}" text-anchor="middle" font-family="sans-serif" font-size="17" fill="${textC}">${i + 1}. ${esc(c.lib)}/${esc(c.name)}</text>`;
    out += `<text x="${gx + colW / 2}" y="${y + 26}" text-anchor="middle" font-family="sans-serif" font-size="14" fill="${textC}" opacity="0.7">match ${c.score} · stroke ${effectiveStroke(c.lib, o.stroke)}</text>`;
  });
  return out + "</svg>";
}

function main() {
  const o = args(process.argv);
  if (!fs.existsSync(NM)) throw new Error("run npm install in tools/icons/ first");
  const { kept, found, total } = rank(o);
  console.log(`searched ${total} non-brand icons in ${LIBS.join(", ")} for: ${o.terms.join(", ")}`);
  console.log("matches per library: " + LIBS.map((l) => `${l} ${found[l]}`).join(", "));
  kept.forEach((c, i) => console.log(`${String(i + 1).padStart(2)}. ${(c.lib + "/" + c.name).padEnd(40)} match ${String(c.score).padStart(4)}  terms: ${c.matched.join(", ")}`));
  for (const l of LIBS) if (!found[l]) console.log(`(no match in ${l}: try other terms before ruling it out)`);
  if (!kept.length) { console.log("nothing found: widen the terms (stages/06-assets/ASSET-SELECTION.md §3)"); return; }
  const slug = o.terms.slice(0, 3).join("-").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "search";
  const dir = path.join(__dirname, "candidates", slug);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, "candidates.json"), JSON.stringify({ query: o, found,
    candidates: kept.map((c, i) => ({ n: i + 1, source: c.lib, name: c.name, license: LICENSES[c.lib], match: c.score, terms: c.matched, tags: c.tags })) }, null, 2));
  if (o.list) { console.log("list written to " + path.relative(process.cwd(), dir)); return; }
  const svg = sheet(o, kept);
  fs.writeFileSync(path.join(dir, "sheet.svg"), svg);
  const { Resvg } = require("@resvg/resvg-js");
  fs.writeFileSync(path.join(dir, "sheet.png"), new Resvg(svg, { font: { loadSystemFonts: true } }).render().asPng());
  console.log("sheet: " + path.relative(process.cwd(), path.join(dir, "sheet.png")) + " (open it and judge with stages/06-assets/ASSET-SELECTION.md §5)");
}

try { main(); } catch (e) { console.error("error: " + e.message); process.exit(1); }
