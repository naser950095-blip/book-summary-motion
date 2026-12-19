#!/usr/bin/env bash
# Install the series' tools once into the executor's fixed tools folder (WORKFLOW.md §2.1 and §6.1, stage 00).
#
#   bash tools/install_tools.sh            # install what is missing, then run tools_check.py
#   bash tools/install_tools.sh --check    # install nothing; only report what is there
#
# Where: ${BSM_ROOT:-$HOME/bsm}/tools, outside every book folder, and never copied into one.
# Needs network access on (in Gemini Task: Task settings > network access). Turning network access off later
# deletes the remote computer's saved files and tools, so this script runs again in the next stage 00.
#
# Sources (official only, each checked before use):
#   VectorCraft, AniCraft, EffectCraft: GitHub releases of storytold/<app>, the Linux tar.gz, checked against
#   the release's SHA256SUMS.txt. Licence MIT or Apache-2.0 (LICENSE-MIT, LICENSE-APACHE in each repository).
#   Cairo and Readex Pro: google/fonts at the pinned commit, checked against the hashes in
#   rules/ARABIC-TYPOGRAPHY.md §2, with OFL.txt beside them.
#   Pillow (PyPI) in a venv; Remotion (npm) in its own folder; ffmpeg/ffprobe from the system package manager.
# A step that fails is reported as missing, and the stages that need that tool stop (WORKFLOW.md §3.1).
set -u

ROOT="${BSM_ROOT:-$HOME/bsm}"
T="$ROOT/tools"
HERE="$(cd "$(dirname "$0")" && pwd)"
CHECK_ONLY=0
[ "${1:-}" = "--check" ] && CHECK_ONLY=1

# Pinned versions: the ones the repository was checked on (project/STATUS.md, rules/PIPELINE.md §2).
VECTORCRAFT_VERSION="${VECTORCRAFT_VERSION:-0.26.0}"
ANICRAFT_VERSION="${ANICRAFT_VERSION:-0.3.0}"
EFFECTCRAFT_VERSION="${EFFECTCRAFT_VERSION:-0.26.0}"
PILLOW_VERSION="13.0.0"
REMOTION_VERSION="4.0.550"
FONTS_COMMIT="ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9"
CAIRO_SHA="667c987182391c91f4e57a2f455b1794fb5e3ee6ca4ef3383e86bb690fa9c964"
READEX_SHA="268bba7e1e8f3b14d798b3fb0e40ebaa3fc39308c9ac0020e2faf6df181cc30e"

case "$(uname -m)" in
  x86_64|amd64) ARCH=x86_64 ;;
  aarch64|arm64) ARCH=aarch64 ;;
  *) ARCH="$(uname -m)" ;;
esac

mkdir -p "$T/bin" "$T/fonts" "$T/downloads"
REPORT="$T/install-report.txt"
: >"$REPORT"
say() { echo "$*" | tee -a "$REPORT"; }

fetch() {  # url dest
  curl -fsSL --retry 3 -o "$2" "$1"
}

install_craft() {  # app version
  local app="$1" ver="$2" dest="$T/$1/$2" base="$1-$2-linux-$ARCH"
  local url="https://github.com/storytold/$app/releases/download/v$ver"
  if [ -x "$dest/bin/$app-cli" ]; then
    ln -sf "$dest/bin/$app-cli" "$T/bin/$app-cli"
    say "ok      $app $ver already installed: $dest/bin/$app-cli"
    return 0
  fi
  if [ "$CHECK_ONLY" = 1 ]; then say "missing $app $ver"; return 1; fi
  local dl="$T/downloads/$app-$ver"
  mkdir -p "$dl"
  if ! fetch "$url/SHA256SUMS.txt" "$dl/SHA256SUMS.txt" || ! fetch "$url/$base.tar.gz" "$dl/$base.tar.gz"; then
    say "FAILED  $app $ver: download from $url failed (network access on? release asset $base.tar.gz present?)"
    return 1
  fi
  if ! (cd "$dl" && grep " \*\?$base.tar.gz\$" SHA256SUMS.txt | sha256sum -c --status -); then
    say "FAILED  $app $ver: $base.tar.gz does not match SHA256SUMS.txt; not installed"
    return 1
  fi
  mkdir -p "$dest"
  tar -xzf "$dl/$base.tar.gz" -C "$dest" --strip-components=1
  if [ ! -x "$dest/bin/$app-cli" ]; then
    say "FAILED  $app $ver: bin/$app-cli not found in the tarball"
    return 1
  fi
  ln -sf "$dest/bin/$app-cli" "$T/bin/$app-cli"
  say "ok      $app $ver installed: $dest/bin/$app-cli (sha256 checked)"
}

install_font() {  # repo-path file sha
  local path="$1" file="$2" sha="$3" dir
  dir="$(dirname "$path")"
  if [ -f "$T/fonts/$file" ] && [ "$(sha256sum "$T/fonts/$file" | cut -d' ' -f1)" = "$sha" ]; then
    say "ok      font $file (sha256 matches)"
    return 0
  fi
  if [ "$CHECK_ONLY" = 1 ]; then say "missing font $file"; return 1; fi
  local enc="${path//\[/%5B}"; enc="${enc//\]/%5D}"
  local raw="https://raw.githubusercontent.com/google/fonts/$FONTS_COMMIT"
  if ! fetch "$raw/$enc" "$T/fonts/$file.part"; then say "FAILED  font $file: download failed"; return 1; fi
  if [ "$(sha256sum "$T/fonts/$file.part" | cut -d' ' -f1)" != "$sha" ]; then
    rm -f "$T/fonts/$file.part"; say "FAILED  font $file: sha256 differs from rules/ARABIC-TYPOGRAPHY.md §2"; return 1
  fi
  mv "$T/fonts/$file.part" "$T/fonts/$file"
  fetch "$raw/$dir/OFL.txt" "$T/fonts/OFL-$(basename "$dir").txt" || say "warning OFL.txt for $dir not fetched"
  say "ok      font $file installed (sha256 checked)"
}

say "BSM tools: $T  (arch $ARCH, $(date '+%Y-%m-%d %H:%M'))"
install_craft vectorcraft "$VECTORCRAFT_VERSION"
install_craft anicraft "$ANICRAFT_VERSION"
install_craft effectcraft "$EFFECTCRAFT_VERSION"
install_font "ofl/cairo/Cairo[slnt,wght].ttf" "Cairo[slnt,wght].ttf" "$CAIRO_SHA"
install_font "ofl/readexpro/ReadexPro[HEXP,wght].ttf" "ReadexPro[HEXP,wght].ttf" "$READEX_SHA"

# Pillow with libraqm, in a venv
if [ -x "$T/venv/bin/python" ] && "$T/venv/bin/python" -c "import PIL" 2>/dev/null; then
  say "ok      Pillow $("$T/venv/bin/python" -c 'import PIL; print(PIL.__version__)') in $T/venv"
elif [ "$CHECK_ONLY" = 1 ]; then
  say "missing Pillow venv"
else
  if python3 -m venv "$T/venv" && "$T/venv/bin/pip" install -q "Pillow==$PILLOW_VERSION"; then
    say "ok      Pillow $PILLOW_VERSION installed in $T/venv"
  else
    say "FAILED  Pillow: venv or pip install failed"
  fi
fi

# Remotion (Node 18+ must already be on the system)
if command -v node >/dev/null 2>&1; then
  if [ -x "$T/remotion/node_modules/.bin/remotion" ]; then
    say "ok      Remotion in $T/remotion"
  elif [ "$CHECK_ONLY" = 1 ]; then
    say "missing Remotion"
  else
    mkdir -p "$T/remotion"
    if (cd "$T/remotion" && { [ -f package.json ] || npm init -y >/dev/null; } && \
        npm install -q "remotion@$REMOTION_VERSION" "@remotion/cli@$REMOTION_VERSION" "@remotion/bundler@$REMOTION_VERSION" \
          "@remotion/renderer@$REMOTION_VERSION" react react-dom >/dev/null 2>&1); then
      say "ok      Remotion $REMOTION_VERSION installed in $T/remotion (its browser downloads on first render)"
    else
      say "FAILED  Remotion: npm install failed"
    fi
  fi
else
  say "missing node (Node 18 or newer): Remotion and the icon tools cannot run"
fi

# ffmpeg and ffprobe
if command -v ffmpeg >/dev/null 2>&1 && command -v ffprobe >/dev/null 2>&1; then
  say "ok      ffmpeg and ffprobe on the system"
elif [ "$CHECK_ONLY" = 0 ] && command -v apt-get >/dev/null 2>&1 && sudo -n true 2>/dev/null; then
  if sudo -n apt-get install -y -qq ffmpeg >/dev/null 2>&1; then say "ok      ffmpeg installed with apt-get"; else say "FAILED  ffmpeg: apt-get install failed"; fi
else
  say "missing ffmpeg/ffprobe (no system package manager with sudo)"
fi

say "report: $REPORT"
python3 "$HERE/tools_check.py" --root "$ROOT"
