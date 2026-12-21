#!/bin/bash
set -u
cd ~/strobe-trials/inbox || exit 1
echo "=== rigged base model .txt ==="
cat "Female rigged base model 1.0 beta"/*.txt 2>/dev/null | head -30
echo
echo "=== VoxAfterHours contents ==="
find "VoxAfterHours_Voice_Pack_-_WHSFX_MP3-DEMO_zqyQVtR" -type f | head -12
find "VoxAfterHours_Voice_Pack_-_WHSFX_MP3-DEMO_zqyQVtR" -type f | sed 's/.*\.//' | tr 'A-Z' 'a-z' | sort | uniq -c
echo
echo "=== Windows_Demo / Koikatsu / Genesis / fg-videos identity ==="
find "Windows_Demo" -maxdepth 3 -type f | head -8
find "Koikatsu_Sunshine_part01" -maxdepth 2 -type f | head -5
find "The_Genesis_Order_part1" -maxdepth 2 -type f | head -5
find "fg-selective-videos-hd.part01" -maxdepth 2 -type f | head -5
echo
echo "=== BLENDER INSPECTIONS ==="
run() {
  echo "--- $1"
  timeout "${2:-300}" blender -b --python ~/strobe-trials-inspect.py -- "$1" 2>/dev/null \
    | grep -E 'INSPECT|ARMATURE|BONES|MESH|KEYS|TOTAL|ACTIONS|IMAGES' | head -40
}
run "Female rigged base model 1.0 beta/model beta 1.0.blend" 180
run "3d-anime-female-mage-character-tier-1/anime_female_mage.glb" 180
run "Female Panties/Bow Panties/Bow Panties.obj" 120
run "Capt_Contessa_Ashford_v2.0.1.blend" 600
run "Roku_V1_packed.blend" 600
echo "=== INSPECT DONE ==="
