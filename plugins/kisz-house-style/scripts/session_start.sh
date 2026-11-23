#!/usr/bin/env bash
# SessionStart hook: house-style reminder, plus the list of personal overlays if any exist.
echo 'KI-Servicezentrum house style: load kisz-writing before drafting prose for others (mails, announcements, READMEs, abstracts, posts); load hpi-corporate-design before styling any slide, document, page or chart; load figures-bw before plotting.'
dir="${KISZ_OVERLAYS:-$HOME/.config/kisz/overlays}"
names=$(cd "$dir" 2>/dev/null && ls -1 -- *.md 2>/dev/null | sed 's/\.md$//' | paste -sd, - | sed 's/,/, /g')
if [ -n "$names" ]; then
  echo "Personal overlays exist for: $names. When using one of these skills, also read $dir/<skill>.md; the overlay wins where it conflicts with the skill."
fi
exit 0
