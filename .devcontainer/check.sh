set -eu
cd "$(dirname "$0")/.."
python3 scripts/validate_catalog.py
python3 scripts/validate_openai_re8ch.py
