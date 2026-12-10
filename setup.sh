#!/usr/bin/env bash
# Bootstrap the TaskTracker API development environment.
#   ./setup.sh                 create .venv and install the dependencies
#   ./setup.sh --python PATH   use another interpreter
#   ./setup.sh --run           start the development server afterwards
set -euo pipefail

PYTHON="python3.12"
RUN_APP="false"
MIN_MAJOR=3
MIN_MINOR=12

log() { printf '[%s] %s\n' "$(date +%H:%M:%S)" "$*"; }
die() { log "ERROR: $*" >&2; exit 1; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --python) [[ $# -ge 2 ]] || die "--python needs a value"; PYTHON="$2"; shift 2 ;;
    --run)    RUN_APP="true"; shift ;;
    -h|--help) echo "usage: $0 [--python PATH] [--run]"; exit 0 ;;
    *) die "unknown option: $1" ;;
  esac
done

command -v "$PYTHON" >/dev/null || die "$PYTHON not found"
"$PYTHON" - "$MIN_MAJOR" "$MIN_MINOR" <<'PY' || die "Python >= 3.12 is required"
import sys
major, minor = int(sys.argv[1]), int(sys.argv[2])
sys.exit(0 if sys.version_info >= (major, minor) else 1)
PY
log "using $("$PYTHON" --version)"

if [[ ! -d .venv ]]; then
  log "creating virtual environment"
  "$PYTHON" -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt
log "dependencies installed: $(pip list 2>/dev/null | wc -l) packages"

if [[ "$RUN_APP" == "true" ]]; then
  log "starting the application on http://127.0.0.1:5000"
  flask --app app run --debug
fi
