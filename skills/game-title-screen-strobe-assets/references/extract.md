# Extraction — the standing two-pass block

Run inside `~/strobe-trials/inbox/` on the workstation. 7-Zip 26
covers zip/7z/tar/tar.gz/tar.bz2/rar. Each archive extracts
into a folder named after itself so nothing collides.

Pass 1 + RAR (multipart sets open from part 1 only):

```bash
for f in *.zip *.7z *.tar.gz *.tar.bz2; do
  [ -f "$f" ] || continue
  d="${f%.*}"
  mkdir -p "$d"
  7z x -y "$f" -o"$d"
done

for f in *.rar; do
  [ -f "$f" ] || continue
  case "$f" in
    *.part01.rar|*.part1.rar) : ;;
    *.part*.rar) echo "later part, handled by part 1: $f"; continue ;;
  esac
  d="${f%.rar}"
  mkdir -p "$d"
  7z x -y "$f" -o"$d"
done
```

Pass 2 — the tar intermediates pass 1 leaves behind
(7z unwraps a compressed tarball in two stages):

```bash
for f in *.tar */*.tar; do
  [ -f "$f" ] || continue
  d="${f%.tar}"
  mkdir -p "$d"
  7z x -y "$f" -o"$d"
done
```

Syntax traps: `"$f"` must stay quoted (spaces in names);
`-o"$d"` has NO space after -o; `-y` stops the loop from
stalling on overwrite prompts; `[ -f ... ] || continue`
skips glob patterns that matched nothing.

Not archives, never extract: `.blend` (already models),
`.psd`, `.rpy`, `.exe` (Windows games run via Proton
as-is), folders already present.
