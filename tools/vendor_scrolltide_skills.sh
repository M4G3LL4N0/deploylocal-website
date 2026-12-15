#!/usr/bin/env bash
# Vendor the MIT-licensed Scrolltide skill instructions into the project.
#
# Reviewed 2026-12-14 from github.com/scrolltide/{ai-studio,shaders,components,sections,ui}-skill
# at their published main revisions (cloned into /tmp/skillrev).
#
# Licences: skill instructions are MIT (see each upstream LICENSE).
# Deliberately EXCLUDED because they are "All rights reserved" build libraries:
#   ai-studio-skill/skills/scrolltide-ai-studio/library/*.md  (except INDEX.md)
#   sections-skill/skills/scrolltide-sections/library/drop-a-line.md
#   all library assets downloaded by those builds
# DeployLocal does not redistribute or resell those builds.
set -euo pipefail
SRC="${1:-/tmp/skillrev}"
DST="$(cd "$(dirname "$0")/.." && pwd)/.opencode/skills/_vendor/scrolltide"
mkdir -p "$DST"

copy_skill() {
  local repo="$1" skill="$2"
  local from="$SRC/$repo/skills/$skill"
  local to="$DST/$skill"
  mkdir -p "$to"
  rsync -a --exclude 'library/' "$from/" "$to/"
  if [ -d "$from/library" ]; then
    mkdir -p "$to/library"
    [ -f "$from/library/INDEX.md" ] && cp "$from/library/INDEX.md" "$to/library/INDEX.md"
  fi
  cp "$SRC/$repo/LICENSE" "$to/LICENSE.upstream"
}

copy_skill ai-studio-skill scrolltide-ai-studio
copy_skill shaders-skill scrolltide-shaders
copy_skill components-skill scrolltide-components
copy_skill sections-skill scrolltide-sections
copy_skill ui-skill scrolltide-ui

cat > "$DST/README.md" <<'EOF'
# Vendored Scrolltide skill instructions

Source: https://github.com/scrolltide (ai-studio-skill, shaders-skill,
components-skill, sections-skill, ui-skill), main branches, reviewed and
copied 2026-12-14.

The skill instruction files (SKILL.md, house-style.md, patterns/, checks.md,
scripts/) are MIT licensed, Copyright (c) 2026 Scrolltide. The original
license text is preserved beside each skill as LICENSE.upstream.

NOT copied: the "library" build sources and downloaded assets, which are
All rights reserved and may not be redistributed. Only library/INDEX.md
(MIT) is retained where it exists.

These are reference material for the DeployLocal internal skills in the
parent directory. DeployLocal skills adapt the principles; they do not
claim Scrolltide authorship of DeployLocal work.
EOF

echo "Vendored into $DST"
