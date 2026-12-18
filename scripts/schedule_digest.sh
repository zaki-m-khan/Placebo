#!/usr/bin/env bash
# Run the weekly digest every Monday at 8am. Add to crontab:
# 0 8 * * 1 cd /path/to/placebo && placebo digest --config config/club.yaml
set -euo pipefail
