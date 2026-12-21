#!/usr/bin/env bash
# inventory2.sh — per-arrival census for packaged arrivals (zips, .exe,
# AppImage). Supersedes inventory.sh for archive arrivals: inventory.sh
# only censuses loose files and cannot see inside an archive.
#
# Usage: inventory2.sh <arrival-file> [more arrival files...]
#
# For each arrival prints: path, byte size, sha256 of the arrival file
# itself, archive entry count, entries whose names suggest license /
# readme / terms text, and entries that are loose model or media files.
# LISTING ONLY: never extracts, never executes arrival content.
set -euo pipefail

if [[ $# -lt 1 ]]; then
    echo "usage: inventory2.sh <arrival-file> [...]" >&2
    exit 2
fi

for arrival in "$@"; do
    list_file="$(mktemp)"
    echo "=== ${arrival}"
    stat -c 'bytes: %s' "${arrival}"
    sha256sum "${arrival}"
    case "${arrival}" in
        *.zip)
            zipinfo -1 "${arrival}" > "${list_file}"
            ;;
        *)
            if ! bsdtar -tf "${arrival}" > "${list_file}" 2>/dev/null; then
                7z l -slt "${arrival}" | grep '^Path = ' | sed 's/^Path = //' > "${list_file}"
            fi
            ;;
    esac
    echo "entries: $(wc -l < "${list_file}")"
    echo "-- license/readme/terms candidates:"
    grep -iE 'licen[cs]e|readme|eula|terms|credits|\.md$|\.txt$' "${list_file}" | head -20 || true
    echo "-- loose model/media files:"
    grep -iE '\.(blend|fbx|gltf|glb|obj|psd|vrm)$' "${list_file}" | head -20 || true
    rm -f "${list_file}"
done
