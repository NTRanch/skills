#!/bin/bash
# Inventory of ~/strobe-trials/inbox: sizes, model files, license/readme files.
set -u
cd ~/strobe-trials/inbox || exit 1
echo "=== TOP LEVEL ==="
ls -1
echo
echo "=== SIZES (dirs) ==="
du -sh -- */ 2>/dev/null | sort -h
echo
echo "=== MODEL FILES (blend/fbx/glb/gltf/vrm/pmx/obj/dae/max/unitypackage) ==="
find . -type f \( -iname '*.blend' -o -iname '*.fbx' -o -iname '*.glb' \
  -o -iname '*.gltf' -o -iname '*.vrm' -o -iname '*.pmx' -o -iname '*.obj' \
  -o -iname '*.dae' -o -iname '*.max' -o -iname '*.unitypackage' \) \
  -printf '%s\t%p\n' 2>/dev/null | sort -rn | head -80
echo
echo "=== LICENSE / README / CREDITS FILES ==="
find . -maxdepth 4 -type f \( -iname 'license*' -o -iname 'licence*' \
  -o -iname 'readme*' -o -iname 'credits*' -o -iname '*eula*' \
  -o -iname 'terms*' -o -iname 'copying*' \) 2>/dev/null | head -60
echo
echo "=== SHA256 OF LOOSE MODEL FILES ==="
find . -maxdepth 1 -type f \( -iname '*.blend' -o -iname '*.psd' \) \
  -exec sha256sum {} \; 2>/dev/null
