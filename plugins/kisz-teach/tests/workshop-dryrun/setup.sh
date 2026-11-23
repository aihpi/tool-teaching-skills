#!/usr/bin/env bash
# Turn the fixture folders into git repositories under DEST and print their file:// URLs.
# The README placeholder __REPO_URL__ becomes the repository's own file:// URL.
# Usage: bash setup.sh DEST
set -euo pipefail
dest=${1:?usage: bash setup.sh DEST}
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$dest"
for v in mini-workshop mini-workshop-unclear mini-workshop-broken; do
  rm -rf "$dest/$v"
  cp -r "$here/fixtures/$v" "$dest/$v"
  sed -i "s|__REPO_URL__|file://$dest/$v|" "$dest/$v/README.md"
  git -C "$dest/$v" init -q -b main
  git -C "$dest/$v" add -A
  git -C "$dest/$v" -c user.name=fixture -c user.email=fixture@example.org commit -q -m "Fixture $v"
  echo "$v file://$dest/$v $(git -C "$dest/$v" rev-parse --short HEAD)"
done
