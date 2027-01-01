#!/usr/bin/env bash
# Use the same Hugo version locally and on the GitHub runner.
set -euo pipefail
cd "$(dirname "$0")/.."
version=0.152.2
sha256=52b6eda6c00f4449d96f0cbfd7300e834c26179c4fe68e0510ef566db52dba04
matches() {
  "$1" version 2>/dev/null | grep -Fq "v${version}-"
}
if matches .tools/hugo; then
  exec .tools/hugo "$@"
elif matches hugo; then
  exec hugo "$@"
fi
if [[ "$(uname -sm)" != "Linux x86_64" ]]; then
  echo "Please install Hugo $version from https://github.com/gohugoio/hugo/releases/tag/v$version" >&2
  exit 1
fi
mkdir -p .tools
archive=$(mktemp .tools/hugo.XXXXXX)
trap 'rm -f "$archive"' EXIT
curl -fLsS --retry 3 "https://github.com/gohugoio/hugo/releases/download/v$version/hugo_${version}_linux-amd64.tar.gz" -o "$archive"
echo "$sha256  $archive" | sha256sum --check -
tar -xzf "$archive" -C .tools hugo
.tools/hugo "$@"
