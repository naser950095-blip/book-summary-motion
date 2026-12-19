#!/usr/bin/env python3
"""Compare candidate music tracks or sound effects before choosing one.

Method and criteria: stages/06-assets/ASSET-SELECTION.md (§4.3, §5.3, §5.4). Licence rules: stages/09-sound/SOUND.md.
Needs ffmpeg/ffprobe, numpy and Pillow. Candidate files and the output stay outside the repository.

  python3 tools/audio_candidates.py --kind music --need-sec 150 --out /path/previews/ch2-music a.mp3 b.mp3 c.wav
  python3 tools/audio_candidates.py --kind sfx --out /path/previews/badge-pop pop1.wav pop2.wav pop3.wav
  add --blind to label the candidates A, B, C... in random order (the key goes to key.json)

What it writes into --out:
  index.html     listening page: every candidate at the SAME loudness, with its measures and pictures.
                 Open it in a browser and listen there; a louder clip always sounds "better", so
                 never compare the original files by ear.
  preview/       the loudness-matched copies the page plays (48 kHz WAV)
  pictures/      waveform and spectrogram of each candidate
  report.json    every measure, for the registry entry

The measures flag what can be measured. They cannot hear vocals, mood, AI generation or a
Content ID claim: those come from listening and from the library's own page (§5.3).
"""
import argparse
import html
import json
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image
except ImportError:
    sys.exit("needs numpy and Pillow (the pipeline's own Python environment)")

SR = 48000
FPS = 30  # project frame rate (stages/07-layers-text/layer-manifest.example.json)


def jsonable(v):
    return v.item() if hasattr(v, "item") else str(v)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,sample_rate,channels",
             "-select_streams", "a:0", "-of", "json", str(path)])
    j = json.loads(r.stdout or "{}")
    s = (j.get("streams") or [{}])[0]
    return {"duration_s": round(float(j.get("format", {}).get("duration", 0) or 0), 3),
            "codec": s.get("codec_name"), "sample_rate": int(s.get("sample_rate", 0) or 0),
            "channels": int(s.get("channels", 0) or 0)}


def ebur128(path):
    err = run(["ffmpeg", "-nostats", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    summ = err[err.rfind("Summary:"):]
    get = lambda pat: (lambda m: float(m.group(1)) if m else None)(re.search(pat, summ))
    return {"lufs_i": get(r"I:\s+(-?[\d.]+) LUFS"), "lra_lu": get(r"LRA:\s+(-?[\d.]+) LU"),
            "true_peak_dbtp": get(r"Peak:\s+(-?[\d.]+) dBFS")}


def decode(path, channels):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", str(max(1, min(channels, 2))),
                        "-ar", str(SR), "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, dtype=np.float32)
    return x.reshape(-1, max(1, min(channels, 2)))


def db(v):
    return float(20 * np.log10(max(float(v), 1e-9)))


def envelope(m, win):
    n = len(m) // win
    return np.sqrt(np.mean(m[: n * win].reshape(n, win) ** 2, axis=1)) if n else np.zeros(1)


def tempo_estimate(m):
    """Rough BPM from the autocorrelation of an onset envelope. An estimate, not a fact."""
    hop, size = 512, 2048
    if len(m) < SR * 8:
        return None
    frames = np.lib.stride_tricks.sliding_window_view(m, size)[::hop] * np.hanning(size)
    spec = np.abs(np.fft.rfft(frames, axis=1))
    flux = np.maximum(np.diff(np.log1p(spec), axis=0), 0).sum(axis=1)
    flux = flux - flux.mean()
    ac = np.correlate(flux, flux, mode="full")[len(flux) - 1:]
    fps = SR / hop
    lags = np.arange(len(ac))
    ok = (lags >= fps * 60 / 180) & (lags <= fps * 60 / 60)
    if not ok.any():
        return None
    lag = lags[ok][np.argmax(ac[ok])]
    return round(60 * fps / lag, 1)


def measure(path, kind):
    r = {"file": str(path), **probe(path), **ebur128(path)}
    x = decode(path, r["channels"] or 1)
    m = x.mean(axis=1)
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    r["sample_peak_dbfs"] = round(db(peak), 2)
    r["clipped_samples"] = int(np.sum(np.abs(x) >= 0.999))
    r["dc_offset"] = round(float(m.mean()), 5) if m.size else 0.0
    thr = 10 ** (-50 / 20)
    loud = np.nonzero(np.abs(m) > thr)[0]
    r["head_silence_ms"] = round(1000 * loud[0] / SR, 1) if loud.size else None
    r["tail_silence_ms"] = round(1000 * (len(m) - 1 - loud[-1]) / SR, 1) if loud.size else None
    active = m[loud[0]: loud[-1] + 1] if loud.size else m
    r["active_rms_dbfs"] = round(db(np.sqrt(np.mean(active ** 2))) if active.size else -180, 2)
    r["crest_db"] = round(r["sample_peak_dbfs"] - r["active_rms_dbfs"], 2)
    # Brightness: energy-weighted spectral centroid of the active part.
    seg = active[: SR * 60]
    if seg.size >= 2048:
        frames = np.lib.stride_tricks.sliding_window_view(seg, 2048)[::1024] * np.hanning(2048)
        spec = np.abs(np.fft.rfft(frames, axis=1)) ** 2
        f = np.fft.rfftfreq(2048, 1 / SR)
        r["centroid_hz"] = round(float((spec * f).sum() / max(spec.sum(), 1e-12)), 0)
    else:
        r["centroid_hz"] = None
    if x.shape[1] == 2 and x.shape[0] > 1:
        l, rr = x[:, 0], x[:, 1]
        den = float(np.sqrt((l ** 2).sum() * (rr ** 2).sum()))
        r["stereo_correlation"] = round(float((l * rr).sum() / den), 3) if den else None
    env = envelope(m, SR // 200)  # 5 ms
    if env.size > 1:
        ipk = int(np.argmax(env))
        r["attack_ms"] = round(5 * max(0, ipk - int(np.argmax(env > env[ipk] * 0.1))), 1)
        below = np.nonzero(env[ipk:] < env[ipk] * 10 ** (-30 / 20))[0]
        r["decay_to_-30db_ms"] = round(5 * below[0], 1) if below.size else None
    if kind == "music":
        r["tempo_bpm_estimate"] = tempo_estimate(m)
        sec = envelope(m, SR)
        r["loudness_per_10s_dbfs"] = [round(db(v), 1) for v in envelope(m, SR * 10)]
        r["quietest_vs_loudest_second_db"] = round(db(sec.max()) - db(max(sec.min(), 1e-6)), 1) if sec.size else None
    return r


def flags(r, kind, need_sec, median_centroid):
    f = []
    if r["clipped_samples"]:
        f.append(f"{r['clipped_samples']} clipped samples")
    if abs(r["dc_offset"]) > 0.01:
        f.append("DC offset")
    if r["sample_rate"] and r["sample_rate"] < 44100:
        f.append(f"low sample rate {r['sample_rate']}")
    if kind == "music":
        if need_sec and r["duration_s"] < need_sec:
            f.append(f"shorter than needed ({r['duration_s']} s < {need_sec} s): needs a clean loop or edit point")
        if (r["lra_lu"] or 0) > 10:
            f.append(f"wide loudness range {r['lra_lu']} LU: may jump under the text")
        if (r["head_silence_ms"] or 0) > 2000:
            f.append(f"starts after {r['head_silence_ms']} ms of silence")
        if r.get("stereo_correlation") is not None and r["stereo_correlation"] < 0:
            f.append("negative stereo correlation: check in mono")
    else:
        frame_ms = 1000 / FPS
        if (r["head_silence_ms"] or 0) > frame_ms:
            f.append(f"head silence {r['head_silence_ms']} ms > 1 frame: trim it or sync slips")
        if r["duration_s"] > 1.5:
            f.append(f"long for an event sound ({r['duration_s']} s)")
        if r.get("attack_ms") is not None and r["attack_ms"] <= 5 and (r["centroid_hz"] or 0) > 4000:
            f.append("very fast and bright: may sound harsh, not soft")
        if median_centroid and r["centroid_hz"]:
            octs = float(np.log2(r["centroid_hz"] / median_centroid))
            if abs(octs) > 1:
                f.append(f"brightness {octs:+.1f} octave from the group: may not sit in one palette")
    return f


def preview(src, dst, gain_db):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", f"volume={gain_db:.2f}dB", "-ar", str(SR), "-c:a", "pcm_s16le", str(dst)])


def pictures(src, out_dir, stem):
    wav, spec = out_dir / f"{stem}-wave.png", out_dir / f"{stem}-spec.png"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex",
         "aformat=channel_layouts=mono,showwavespic=s=900x140:scale=sqrt:colors=#F6C927", "-frames:v", "1", str(wav)])
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-lavfi",
         "showspectrumpic=s=900x220:legend=0:scale=log:fscale=log:color=magma", str(spec)])
    sheet = out_dir / f"{stem}.png"
    ims = [Image.open(p).convert("RGB") for p in (wav, spec) if p.exists()]
    if ims:
        canvas = Image.new("RGB", (max(i.width for i in ims), sum(i.height for i in ims)), "#0F071C")
        y = 0
        for i in ims:
            canvas.paste(i, (0, y))
            y += i.height
        canvas.save(sheet)
    for p in (wav, spec):
        p.unlink(missing_ok=True)
    return sheet.name if ims else None


def page(items, kind, target, out):
    rows = []
    keys = ["duration_s", "lufs_i", "lra_lu", "true_peak_dbtp", "active_rms_dbfs", "crest_db", "centroid_hz",
            "head_silence_ms", "attack_ms", "decay_to_-30db_ms", "tempo_bpm_estimate", "stereo_correlation"]
    for it in items:
        r = it["report"]
        meas = "".join(f"<tr><td>{k}</td><td>{html.escape(str(r.get(k)))}</td></tr>" for k in keys if r.get(k) is not None)
        fl = "".join(f"<li>{html.escape(x)}</li>" for x in r["flags"]) or "<li class=ok>no measured problem</li>"
        rows.append(f"""<section><h2>{html.escape(it['label'])}</h2>
<audio controls preload="metadata" src="preview/{html.escape(it['preview'])}"></audio>
<p class=small>played at {target} {'LUFS' if kind == 'music' else 'dBFS RMS'} (gain {it['gain_db']:+.1f} dB){' - limited by peak, not fully matched' if it['limited'] else ''}</p>
<img src="pictures/{html.escape(it['picture'] or '')}" alt="">
<ul>{fl}</ul><table>{meas}</table></section>""")
    checks = ("<li>Vocals or lyrics? (music must have none)</li><li>Mood and energy fit the chapter?</li>"
              "<li>Stays under the on-screen text, no sudden jumps?</li><li>Clean edit or loop points?</li>"
              if kind == "music" else
              "<li>Matches the visual event (pop, flip, tick, whoosh)?</li><li>Soft, not harsh?</li>"
              "<li>Sounds like one family with the series palette?</li><li>Clean start, no tail noise?</li>")
    doc = f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>{kind} candidates</title>
<style>body{{font-family:sans-serif;background:#0F071C;color:#FFFDF9;max-width:980px;margin:auto;padding:20px}}
section{{border-top:1px solid #4A226D;padding:12px 0}}audio{{width:100%}}img{{max-width:100%}}
td{{padding:2px 10px;font-size:13px}}li{{color:#F6C927}}li.ok{{color:#2BB673}}.small{{font-size:13px;opacity:.75}}</style>
<h1>{kind} candidates</h1>
<p>All clips play at the same loudness. Listen on headphones and on small speakers, then once with the scene playing.
Not measurable here, check by ear and on the library page (stages/06-assets/ASSET-SELECTION.md §5):</p><ul>{checks}
<li>Licence, AI label and Content ID risk recorded from the library page</li></ul>
{''.join(rows)}</html>"""
    (out / "index.html").write_text(doc, encoding="utf8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--kind", choices=["music", "sfx"], required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--need-sec", type=float, default=0, help="music: seconds the track must cover")
    ap.add_argument("--target", type=float, default=None, help="preview level: LUFS for music (default -16), RMS dBFS for sfx (default -20)")
    ap.add_argument("--blind", action="store_true", help="label candidates A, B, C in random order")
    o = ap.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("needs ffmpeg and ffprobe")
    out = Path(o.out)
    (out / "preview").mkdir(parents=True, exist_ok=True)
    (out / "pictures").mkdir(exist_ok=True)
    target = o.target if o.target is not None else (-16.0 if o.kind == "music" else -20.0)
    files = [Path(f) for f in o.files]
    reports = [measure(f, o.kind) for f in files]
    cents = [r["centroid_hz"] for r in reports if r["centroid_hz"]]
    med = float(np.median(cents)) if len(cents) >= 3 else None
    order = list(range(len(files)))
    if o.blind:
        random.shuffle(order)
    items, key = [], {}
    for pos, i in enumerate(order):
        r = reports[i]
        r["flags"] = flags(r, o.kind, o.need_sec, med)
        label = chr(65 + pos) if o.blind else f"{pos + 1}. {files[i].name}"
        key[label] = str(files[i])
        level = r["lufs_i"] if o.kind == "music" and r["lufs_i"] not in (None, -70.0) else r["active_rms_dbfs"]
        gain = target - level
        limited = False
        tp = r["true_peak_dbtp"] if r["true_peak_dbtp"] is not None else r["sample_peak_dbfs"]
        if tp + gain > -1.0:  # keep the preview below -1 dBTP rather than clip it
            gain, limited = -1.0 - tp, True
        stem = f"c{pos + 1:02d}"
        preview(files[i], out / "preview" / f"{stem}.wav", gain)
        items.append({"label": label, "preview": f"{stem}.wav", "gain_db": gain, "limited": limited,
                      "picture": pictures(files[i], out / "pictures", stem), "report": r})
        print(f"{label}: {r['duration_s']} s, {r['lufs_i']} LUFS, LRA {r['lra_lu']}, centroid {r['centroid_hz']} Hz"
              + (f", ~{r['tempo_bpm_estimate']} BPM" if r.get("tempo_bpm_estimate") else "")
              + (" | " + "; ".join(r["flags"]) if r["flags"] else ""))
    page(items, o.kind, target, out)
    (out / "report.json").write_text(json.dumps([it["report"] | {"label": it["label"]} for it in items],
                                                ensure_ascii=False, indent=2, default=jsonable), encoding="utf8")
    if o.blind:
        (out / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=2), encoding="utf8")
        print("blind labels: the key is in key.json (open it only after choosing)")
    print(f"listening page: {out / 'index.html'}")


if __name__ == "__main__":
    main()
