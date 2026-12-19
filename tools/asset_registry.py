#!/usr/bin/env python3
"""Look up and check the asset registry (assets/registry.jsonl).

Method: stages/06-assets/ASSET-SELECTION.md. Field reference: assets/README.md.
Standard library only.

  python3 tools/asset_registry.py lookup ساعة          # before any search: is it decided already?
  python3 tools/asset_registry.py lookup "time,deadline"
  python3 tools/asset_registry.py show icon.clock
  python3 tools/asset_registry.py validate              # run after every edit of the registry
"""
import json
import re
import sys
from pathlib import Path

REG = Path(__file__).resolve().parent.parent / "assets" / "registry.jsonl"
TYPES = {"icon", "photo", "drawn", "generated", "music", "sfx"}
STATUSES = {"approved", "provisional", "legacy", "rejected"}
LIBS = {"lucide", "tabler", "phosphor", "heroicons"}
VISUAL = {"icon", "photo", "drawn", "generated"}
LEVELS = {"identity", "key", "supporting", "ambient"}  # stages/06-assets/ASSET-LEVELS.md §1
SCOPES = {"series", "book", "scene"}
CARDS = REG.parent / "identity"
# The asset library on Drive (stages/06-assets/ASSET-LEVELS.md §6), keys relative to BSM-library/:
# <category>/<topic>/<id>/<version>/. It replaced the Cloudflare R2 bucket on 2026-12-19 with the same keys.
CATEGORIES = {"characters", "objects", "scenes", "icons", "ornaments", "identity"}
TOPICS = {"people", "business", "money", "health", "education", "nature", "technology", "emotions", "history", "books"}
STYLES = {"flat-v1"}  # rules/STYLE-GUIDE.md §2: the one allowed series style name
# A token, a signed link or any secret never goes into the repo (stages/06-assets/ASSET-LEVELS.md §6.5)
MOTION_STATUS = {"tested", "untested"}   # a motion recorded for reuse (stages/06-assets/ASSET-LEVELS.md §5.7)
MOTION_KINDS = {"idle", "gesture", "walk"}      # skills/core/anicraft-part-animation/SKILL.md P7
MOTION_RIGS = {"parenting", "armature"}         # same skill, P1
STEP_FRAMES = (12, 16)   # a normal walk at 30 fps, rules/DESIGN-SYSTEM.md §2.1 (inferred; pace_note to step out of it)
SECRET = re.compile(r"(?i)x-amz-(signature|credential|security-token)|[?&](sig|signature|token|access_token|"
                    r"api_key|key|secret|password)=|\bbearer\s+\S|authorization\s*:|\b(r2|cf|aws)_?(token|secret)")


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from strings(k)
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def load():
    rows = []
    for n, line in enumerate(REG.read_text(encoding="utf8").splitlines(), 1):
        if line.strip() and not line.lstrip().startswith("//"):
            try:
                rows.append((n, json.loads(line)))
            except json.JSONDecodeError as e:
                sys.exit(f"line {n}: not valid JSON: {e}")
    return rows


def norm(s):
    """Lower-case, strip Arabic diacritics and tatweel, unify alef/yaa/taa marbuta forms."""
    s = re.sub(r"[\u064B-\u0652\u0640]", "", str(s).lower())
    return s.translate(str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ى": "ي", "ة": "ه"}))


def text_of(e):
    parts = [e.get("id", ""), e.get("concept", ""), e.get("note", ""), e.get("category", ""), e.get("topic", ""),
             e.get("style", "")] + list(e.get("aliases", []))
    c = e.get("chosen") or {}
    parts += [c.get("name", ""), c.get("title", ""), c.get("kind", "")]
    return norm(" ".join(map(str, parts)))


def lookup(q):
    terms = [norm(t.strip()) for t in re.split(r"[,،]", q) if t.strip()]
    hits = [e for _, e in load() if any(t in text_of(e) for t in terms)]
    if not hits:
        print("not in the registry: search as stages/06-assets/ASSET-SELECTION.md §3 says, then add an entry")
    order = {"approved": 0, "provisional": 1, "legacy": 2, "rejected": 3}
    for e in sorted(hits, key=lambda e: order.get(e.get("status"), 9)):
        c = e.get("chosen") or {}
        what = "/".join(str(c[k]) for k in ("source", "name") if c.get(k)) or c.get("title") or c.get("source_ref") or "-"
        print(f"{e['id']:<28} {e.get('status', '?'):<11} {e.get('type', '?'):<9} {what:<34} {e.get('concept', '')}")
        if e.get("status") == "rejected":
            print(f"{'':<28} rejected because: {e.get('reason', '?')}")
        elif e.get("status") == "legacy":
            print(f"{'':<28} legacy: compare candidates before reusing (§7)")


def show(i):
    for _, e in load():
        if e.get("id") == i:
            print(json.dumps(e, ensure_ascii=False, indent=2))
            return
    sys.exit("no entry " + i)


def problems(n, e, seen, kinds):
    p = []
    req = lambda cond, msg: None if cond else p.append(f"line {n} ({e.get('id', '?')}): {msg}")
    t, s, c = e.get("type"), e.get("status"), e.get("chosen") or {}
    req(e.get("id"), "missing id")
    req(e.get("id") not in seen, "duplicate id")
    req(t in TYPES, f"type must be one of {sorted(TYPES)}")
    req(str(e.get("id", "")).startswith(f"{t}."), f"id must start with '{t}.'")
    req(s in STATUSES, f"status must be one of {sorted(STATUSES)}")
    req(e.get("concept"), "missing concept (Arabic, what the element must say)")
    req(not any(SECRET.search(x) for x in strings(e)),
        "looks like a token, a signed link or a secret: never write one into the repo (stages/06-assets/ASSET-LEVELS.md §6.5)")
    req(isinstance(e.get("aliases"), list) and e["aliases"], "aliases: list the words a later search would use")
    req((e.get("decided") or {}).get("date"), "decided.date missing")
    if s == "rejected":
        req(e.get("reason"), "a rejected entry needs a reason, so nobody proposes it again")
        return p
    req(c, "chosen missing")
    if s in ("approved", "provisional"):
        req(len((e.get("searched") or {}).get("terms", [])) >= 3, "searched.terms: at least 3 search terms (§3)")
        req(len(e.get("candidates", [])) >= 2, "candidates: record the compared candidates and why each lost (§6)")
        req((e.get("decided") or {}).get("preview"), "decided.preview: which sheet or page the choice was made on (§4)")
    lv = e.get("level")
    if lv is not None or (t in VISUAL and s in ("approved", "provisional")):
        req(lv in LEVELS, f"level must be one of {sorted(LEVELS)} (stages/06-assets/ASSET-LEVELS.md §1)")
    if e.get("scope") is not None:
        req(e["scope"] in SCOPES, f"scope must be one of {sorted(SCOPES)}")
    if lv == "identity":
        req(e.get("scope") in ("series", "book"), "an identity element needs scope series or book (§1.2)")
        if s in ("approved", "provisional"):
            card = str(c.get("card", ""))
            req(card == f"assets/identity/{e.get('id')}.md", f"chosen.card must be assets/identity/{e.get('id')}.md")
            req(not card or (CARDS.parent.parent / card).is_file(), f"identity card {card} not found")
    in_library = c.get("master") is not None or (t == "drawn" and s == "approved" and (
        lv == "identity" or "vectorcraft" in str(c.get("source_ref", "")).lower()))
    if in_library:
        # an approved custom vector lives in the Drive asset library, and the registry is how it is found (§6.3)
        req(t == "drawn", "only drawn vector elements go to the asset library: no audio, video, photos or exports (§6.1)")
        cat, top, v, m = e.get("category"), e.get("topic"), str(c.get("version", "")), str(c.get("master", ""))
        req(cat in CATEGORIES, f"category must be one of {sorted(CATEGORIES)} (§6.2)")
        req(top in TOPICS, f"topic must be one of {sorted(TOPICS)} (§6.2)")
        req((cat == "identity") == (lv == "identity"), "category identity is for level identity elements, and only them (§6.2)")
        req(e.get("style") in STYLES, f"style must be one of {sorted(STYLES)}: the series style in rules/STYLE-GUIDE.md §2 (§6.3)")
        req(re.fullmatch(r"v[1-9][0-9]*", v), "chosen.version must be v1, v2, ...")
        req(m == f"{cat}/{top}/{e.get('id')}/{v}/",
            f"chosen.master must be the library key {cat}/{top}/{e.get('id')}/{v}/ only: no Drive link, file id or token (§6.5)")
        req(re.fullmatch(r"[0-9a-f]{64}", str(c.get("sha256", ""))),
            "chosen.sha256: sha256 of the approved SVG, as rig.json gives it (§6.3)")
        parts = c.get("parts")
        req(isinstance(parts, list) and all(isinstance(x, str) and re.fullmatch(r"[a-z][a-z0-9-]*", x) for x in parts),
            "chosen.parts: the part names from the rig check, or [] for a static element (§6.3)")
        cols = c.get("colors")
        req(isinstance(cols, list) and cols and all(re.fullmatch(r"#[0-9A-Fa-f]{6}", str(x)) for x in cols),
            "chosen.colors: the #RRGGBB colours in the element (§6.3)")
    if e.get("motions") is not None:
        p += motion_problems(n, e, c)
    if t == "icon":
        req(c.get("source") in LIBS, f"chosen.source must be one of {sorted(LIBS)}")
        req(c.get("name") and c.get("kind"), "chosen.name and chosen.kind needed (kind = PNG name)")
        req(re.fullmatch(r"#[0-9A-Fa-f]{6}", str(c.get("color", ""))), "chosen.color must be #RRGGBB")
        req(c.get("kind") not in kinds, "chosen.kind already used by another icon entry")
        kinds.add(c.get("kind"))
    if t in ("photo", "drawn", "generated"):
        req(c.get("source_ref"), "chosen.source_ref: link, drawing file or generator and prompt")
        req(c.get("no_watermark_or_logo") is True, "chosen.no_watermark_or_logo must be true (stages/06-assets/VISUAL-ASSETS.md §2)")
    if t in ("music", "sfx"):
        for k in ("title", "library", "url", "license"):
            req(c.get(k), f"chosen.{k} missing (stages/09-sound/SOUND.md §2)")
        req(c.get("ai_generated") is False, "chosen.ai_generated must be false: AI audio is not allowed (stages/09-sound/SOUND.md)")
        req(c.get("license_proof"), "chosen.license_proof: where the written licence is kept (outside the repo)")
        if c.get("attribution_required"):
            req(c.get("attribution"), "attribution_required is true: copy the attribution text exactly")
        if t == "music":
            req(c.get("vocals") is False, "music must have no vocals or lyrics (stages/09-sound/SOUND.md §2)")
        if s == "approved":
            req(e.get("listened_by"), "audio is approved only after a person listened: set listened_by (§4.3)")
    return p


def motion_problems(n, e, c):
    """Motions made in AniCraft and kept for reuse (§5.7). A tested motion is an approved one: its
    .anicraft file sits in the Drive asset library next to the element's version, and the keys stay here for search and rebuild."""
    p = []
    req = lambda cond, msg: None if cond else p.append(f"line {n} ({e.get('id', '?')}) motions: {msg}")
    ms = e["motions"]
    parts = c.get("parts") or []
    req(e.get("type") == "drawn", "only a drawn element with parts has motions")
    if not isinstance(ms, list) or not ms:
        req(False, "a list of motions, or leave the field out")
        return p
    names = set()
    for m in ms:
        if not isinstance(m, dict):
            req(False, "each motion is an object")
            continue
        nm = str(m.get("name", ""))
        req(re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", nm), f"name {nm!r}: lower-case words joined by hyphens")
        req(nm not in names, f"duplicate motion {nm!r}")
        names.add(nm)
        req(m.get("tool") == "anicraft", f"{nm}: tool must be anicraft")
        req(str(m.get("anicraft_version", "")).strip(), f"{nm}: anicraft_version (the AniCraft build it was made in)")
        req(m.get("fps") == 30, f"{nm}: fps must be 30 (rules/PIPELINE.md §5)")
        fr = m.get("frames")
        req(isinstance(fr, int) and fr > 0, f"{nm}: frames, a whole number above 0")
        req(isinstance(m.get("loop"), bool), f"{nm}: loop true or false")
        req(str(m.get("ease", "")).strip(), f"{nm}: ease, the easing used between keys")
        req(m.get("kind") in MOTION_KINDS, f"{nm}: kind must be one of {sorted(MOTION_KINDS)}")
        req(m.get("rig") in MOTION_RIGS, f"{nm}: rig must be one of {sorted(MOTION_RIGS)}")
        if m.get("kind") == "walk":
            walk_problems(req, nm, m, fr, parts)
        req(m.get("status") in MOTION_STATUS, f"{nm}: status must be one of {sorted(MOTION_STATUS)}")
        master = str(c.get("master") or "")
        if m.get("status") == "tested":
            req(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(m.get("tested", ""))),
                f"{nm}: tested, the date the PNG sequence was checked in a real scene")
            req(master, f"{nm}: an approved motion goes to the asset library with its element, so the element needs chosen.master (§6)")
            req(m.get("file") == f"{master}motions/{nm}.anicraft",
                f"{nm}: file must be the library key {master or '<chosen.master>'}motions/{nm}.anicraft only: "
                "no Drive link, file id or token (§5.6, §6.5)")
            req(re.fullmatch(r"[0-9a-f]{64}", str(m.get("sha256", ""))),
                f"{nm}: sha256 of the .anicraft file as saved (§5.7)")
        else:
            req(m.get("file") is None, f"{nm}: an untested motion stays in the scene folder, not in the asset library: leave file out")
        keys = m.get("keys")
        if not isinstance(keys, dict) or not keys:
            req(False, f"{nm}: keys, {{part: [[frame, degrees], ...]}}")
            continue
        for part, ks in keys.items():
            req(part in parts, f"{nm}: {part!r} is not in chosen.parts")
            ok = isinstance(ks, list) and len(ks) >= 2 and all(
                isinstance(k, list) and len(k) in (2, 3) and all(isinstance(v, (int, float)) for v in k) for k in ks)
            req(ok, f"{nm}.{part}: at least two keys [frame, degrees] or [frame, degrees, scale]")
            if ok and isinstance(fr, int):
                f = [k[0] for k in ks]
                req(f == sorted(f) and len(set(f)) == len(f) and f[0] >= 0 and f[-1] <= fr,
                    f"{nm}.{part}: key frames rising, 0-based, none past frames ({fr})")
                if m.get("loop"):
                    pose = lambda k: (k[1], k[2] if len(k) == 3 else 1)   # scale 1 when left out
                    req(pose(ks[0]) == pose(ks[-1]), f"{nm}.{part}: a loop ends on the pose it starts on")
    return p


def walk_problems(req, nm, m, fr, parts):
    """A walk cycle (skill P8, P9, R3): timing, travel from stride, and the stance frames of each foot.
    Problems go through the caller's req."""
    sp, fps_, tr = m.get("stride_px"), m.get("frames_per_step"), m.get("travel_px_per_frame")
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0
    req(m.get("rig") == "armature", f"{nm}: a walk plants its feet with IK, so rig must be armature (P1)")
    req(m.get("loop") is True, f"{nm}: a walk cycle loops")
    req(num(sp), f"{nm}: stride_px, the stride length in stage px")
    req(isinstance(fps_, int) and not isinstance(fps_, bool) and fps_ > 0, f"{nm}: frames_per_step, a whole number")
    req(num(tr), f"{nm}: travel_px_per_frame = stride_px / frames_per_step (P9)")
    if isinstance(fps_, int) and fps_ > 0:
        lo, hi = STEP_FRAMES
        req(lo <= fps_ <= hi or str(m.get("pace_note", "")).strip(),
            f"{nm}: frames_per_step {fps_} is outside {lo}-{hi} for a normal walk: fix it, or say why in pace_note")
        if isinstance(fr, int):
            req(fr == 2 * fps_, f"{nm}: a walk cycle is two steps, so frames must be {2 * fps_}")
        if num(sp) and num(tr):
            req(abs(tr - sp / fps_) <= 0.01, f"{nm}: travel_px_per_frame must be {sp / fps_:.3f} "
                "(stride_px / frames_per_step), or the feet slide (P9)")
    cs = m.get("contacts")
    if not isinstance(cs, dict) or not cs:
        req(False, f"{nm}: contacts, {{foot part: [[first, last], ...]}}, the stance frames of each foot (R3)")
        return
    for part, spans in cs.items():
        req(part in parts, f"{nm}: contacts {part!r} is not in chosen.parts")
        ok = isinstance(spans, list) and spans and all(
            isinstance(x, list) and len(x) == 2 and all(isinstance(v, int) and not isinstance(v, bool) for v in x)
            and 0 <= x[0] <= x[1] for x in spans)
        req(ok, f"{nm}.contacts.{part}: a list of [first, last] stance frames, 0-based")
        if ok and isinstance(fr, int):
            req(all(x[1] < fr for x in spans), f"{nm}.contacts.{part}: frames past frames ({fr})")


def validate():
    seen, kinds, issues, rows = set(), set(), [], load()
    for n, e in rows:
        issues += problems(n, e, seen, kinds)
        seen.add(e.get("id"))
    for i in issues:
        print(i)
    print(f"{len(rows)} entries, {len(issues)} problems")
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("lookup", "show", "validate"):
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "validate":
        validate()
    elif len(sys.argv) < 3:
        sys.exit(__doc__)
    elif cmd == "lookup":
        lookup(" ".join(sys.argv[2:]))
    else:
        show(sys.argv[2])
