---
name: game-lang-translate-image-text
description: >
  Translate text baked into images and game textures: the staged
  pipeline detect → OCR → translate → inpaint → re-typeset →
  reinject-or-override, engine choices with their licences, the
  OCR hallucination gate, the vertical-text reading-order trap,
  re-typesetting rules, and the runtime-overlay residue route for
  text that cannot be baked. Drives ardor's loc_ocr_image and
  loc_image_pipeline_job. Use when a localization census finds
  image-carried text, when translating manga/comic pages or UI
  textures, or when deciding whether a texture gets the baked
  pipeline or an overlay. Trigger keywords: image text translation,
  translate text in images, OCR Japanese texture, manga-ocr,
  inpaint lettering, re-typeset, baked text, runtime overlay,
  LunaTranslator. Do not use for string-table or script text — that is game-lang-localize-shipped-title's surface.
compatibility: Requires the ardor loc_ocr_image and loc_image_pipeline_job surface on primo and the estate OCR/inpaint tooling of record.
metadata:
  origin_lane: ntranch
  domain: game-development
  content_label: adult
---

# Image-Text Translation — the baked-text pipeline

Text that lives inside pixels, not string tables. This is the
image half of game localization (the string half is
**game-lang-localize-shipped-title**); it also stands alone for manga,
comics, and standalone artwork. Evidence of record:
`~/workspace/research_notes/image-text-translation-research-20261212-0024/report.md`
— engine figures there are project/community claims, not estate
measurements; re-verify at install time. Tool surface: ardor
group 21 — `loc_ocr_image` (single image), `loc_image_pipeline_job`
(batch, Tasks-augmented), `loc_artifact_register` (ledger) — per
`~/workspace/localization-tooling-20261211/RECORD.md` §1.2/§1.3.

## 1. Stage map

```
extract → triage → detect → OCR → translate → inpaint → re-typeset → reinject / override → QA
```

1. **Extract.** UnityPy (MIT, scripted) for the inventory +
   manifest; AssetRipper (GPL-3.0, script route only, never
   linked) for visual browsing. Record per texture: bundle →
   name/pathID → size/format (DXT/BC, ASTC, RGBA) → sprite-atlas
   membership. Census first, pipeline second — most textures in a
   real build carry no text at all (proven in the Papakatsu
   census: 1 text-bearing artwork in 2,005 textures).
2. **Triage (manual, unavoidable).** Classify each text-bearing
   texture: (a) flat UI/signage on solid or simple background,
   (b) text over illustration, (c) text *integrated* into the art
   (lettering that is the drawing, SFX), (d) atlases with many
   small labels. Only (a)+(b) automate well; (c) goes to §6.
3. **Detect.** Comic Text Detector (GPL-3.0 — external command
   only, never vendored/linked into ardor) gives boxes, text
   lines, and the per-pixel segmentation mask the inpaint and
   typeset stages consume. PaddleOCR detection is the alternative
   for clean print-like UI.
4. **OCR.** Per crop, §2. Via `loc_ocr_image` for singles (the
   image's sha256 is ledgered; the reading lands UNVERIFIED).
5. **Translate.** In context — whole texture / whole scene batch,
   glossary in hand — via the workspace's configured local engine
   (`loc_translate_job` class). Never line-by-line in isolation
   where avoidable.
6. **Inpaint.** §3. Flat fill before neural, always.
7. **Re-typeset.** §4. Horizontal English, auto-fit to the
   cleaned mask.
8. **Reinject or override.** §5. Override is the default for
   Unity builds; reinjection is the exception with rules.
9. **QA.** Every low-confidence OCR item and every texture with
   text over faces/hands/detailed art gets a human pass, plus a
   sample of the clean ones. The pipeline's per-image status
   stays `needs_review` until that pass clears it.

Batch shape: `loc_image_pipeline_job` runs detect → OCR →
translate → inpaint → re-typeset over a directory as a Tasks job
(handle before work, `loc_job_status` / `loc_job_result`
in-band), stages executed by operator-configured local commands.
The server bundles no engine and no font.

## 2. OCR — engine choice and the hallucination gate

No single engine wins everywhere. The documented default pairing
is **detector (CTD or Paddle) → manga-ocr on crops**.

| Engine | Licence | Role and limits |
|---|---|---|
| manga-ocr | Apache-2.0 | Specialist recognizer for stylized / vertical / furigana text inside a crop; reads a whole multi-line bubble in one pass. **Recognizer only — no detection.** Resizes crops to 224×224 (accuracy drops on long text); Japanese only; **hallucinates plausible text on text-free images** (see gate below). |
| PaddleOCR (PP-OCRv5/v6) | Apache-2.0 | Best general detector+recognizer for clean, print-like game text; fastest to batch. **Vertical reading order is broken as emitted** (§2.1). Weak on handwriting and untrained display fonts. |
| Tesseract 5 (`jpn` + `jpn_vert`) | Apache-2.0 | CPU fallback only. With the right PSM it is the correct-order vertical reader out of the box; page-segmentation defaults fail badly on game images and it is very weak on text over art. |
| EasyOCR | Apache-2.0 | Do not choose for new work: effectively unmaintained, worst of the three on the CJK probe, struggles with vertical/dense stylized text. |

Cloud vision (Google Cloud Vision class) is an optional QA second
opinion only — paid after a small free tier, images leave the
machine, never the load-bearing engine. AWS Textract does not
support Japanese at all; rule it out by name.

### 2.1 The vertical-text reading-order trap

PaddleOCR on vertical Japanese recognized ~94% of characters but
emitted columns **left-to-right**, yielding 73–85% CER as emitted
— the text reads as nonsense, not as an error. Any pipeline using
Paddle detection/recognition on vertical text must reorder
columns (right-to-left, top-to-bottom) itself, and multi-bubble
reading order (right-to-left, top-to-bottom) is the same trap at
page level. manga-ocr reads vertical text in-order inside a crop,
which is why it is the default recognizer for vertical material.
A wrong-order translation that reaches the typeset stage is a
silent defect — check order at OCR review, not at QA.

### 2.2 The hallucination gate (GATE — human, recorded)

manga-ocr invents plausible Japanese on blank or decorative
crops. Therefore, as wired in ardor (RECORD §1.3):

- Every OCR result lands **UNVERIFIED**; the image is ledgered by
  sha256 in the workspace image ledger.
- The pipeline's per-image status stays `needs_review` until a
  human-facing review step clears it.
- UNVERIFIED OCR is never fed into a translation job silently —
  the job names the entries it consumed.
- Any fully automated run without this gate *will* bake invented
  dialogue into some textures. There is no confidence threshold
  that substitutes for the review step on flagged items.

## 3. Inpainting / erasure

- **Flat fill first.** Text on a solid colour, gradient, or
  repeating pattern gets a sampled flat/gradient fill or
  PatchMatch — faster, deterministic, cleaner than any neural
  inpainter. Reserve neural inpainting for text over
  illustration.
- **IOPaint / LaMa** (Apache-2.0; lama-manga fine-tune MIT) is the
  scriptable default: batch CLI, strong on periodic texture,
  screentone, and speed lines; blurs on large masks and does not
  remove shadows/reflections of the removed thing.
- **AOT-GAN** (via the whole-image tools) for bubble interiors and
  line art; weaker on complex colour art.
- **Diffusion inpainting is selective-only:** best at inventing
  plausible complex background, but slow, non-deterministic, can
  hallucinate lettering-like marks, and heavy. **Qwen-Image
  inpainting is EXCLUDED — research/evaluation-only licence.**
- Expectation setting: plain bubble interiors ≈ solved;
  screentone/pattern ≈ good; detailed colour illustration, faces
  and hands behind text ≈ visibly repaired at best — player-
  readable, not invisible.

## 4. Re-typesetting rules

- **Horizontal English, always.** Japanese vertical columns
  become horizontal English. Never set English vertically.
- **Fit to the cleaned mask, not the rectangle.** Auto-fit font
  size against the usable width per row inside the irregular
  cleaned region (scanline fitting); binary-search/auto-shrink
  is the documented state of the art.
- **The failure ladder, in order:** smaller type → tighter
  leading/tracking (≈93–94% horizontal scale max before it looks
  distorted) → reword the translation shorter → enlarge/redraw
  the box (manual) → overflow into a caption (manual decision).
- **Never below ~60%** of the original cap height. In a Unity
  sprite atlas or TMP sprite sheet the pixel box cannot grow
  without breaking UVs — shorten the translation instead of
  shrinking past the floor; readability in-game collapses below
  it.
- **One consistent dialogue font**, matched by *role and weight*
  (regular dialogue, bold-italic emphasis, distinct face for
  narration/signage), consistent size across a scene even where
  individual boxes could fit larger. Do not chase glyph-for-glyph
  matching of the Japanese display face.
- **Fonts are a licence line, not a bundle:** the standard comic
  dialogue fonts (Wild Words, Anime Ace) are **commercial** —
  ardor ships no font; the re-typeset stage takes an
  operator-named font file whose licence the operator holds.
  Check free alternatives' licences individually.

## 5. Reinject vs override

- **Override (default for Unity builds):** ship the re-typeset
  texture as a ResourceRedirector / XUnity resource-redirection
  override — no `.assets` rewrite, trivially reversible, survives
  as a drop-in. This is how the Papakatsu route C handles its one
  logo artwork (2 textures). Register the override with
  `loc_artifact_register`.
- **Reinjection (exception):** UABEA (MIT) texture import or
  UnityPy scripted replacement, only at **identical name,
  dimensions, format and compression**; re-encode to the original
  format; then diff-test in-game for atlas bleeding, mip
  artefacts (regenerate mips or the English blurs/bleeds at
  distance), and UI scaling. A reinjected texture set is a
  per-game-version artefact — a game update can break it.
- **Display lettering / logos:** stylized title lettering is an
  artist redraw, not a pipeline output. The tooling ledgers the
  override artifact; it does not generate it (RECORD §1.3 gate).

## 6. Demote to overlay — the runtime residue route

Demote a texture (or a whole title's residue) to overlay-only
when any of these hold:

- Text is **integrated into the art** — carved signs, lettering
  wrapped on objects in perspective, SFX/onomatopoeia (standard
  practice: leave the source SFX, add a small English gloss
  nearby; no tool re-typesets in perspective convincingly).
- The texture is **too low-resolution** to re-typeset legibly
  (glyphs near 12 px; upscaling helps OCR reading but the
  re-typeset is still capped by the original pixel box).
- Reinjection is blocked: encrypted/protected bundles,
  Addressables remote catalogs, atlas constraints that make any
  edit bleed.
- The text is **runtime-only residue** — composed or drawn in
  ways the baked pipeline cannot reach.

The overlay route (named, not wrapped — these are GPL-3.0
external tools): **LunaTranslator class** — HOOK first (exact
strings, no OCR error), emulator hooks where applicable, OCR
screen-region mode as fallback with stability detection so OCR
doesn't re-fire every frame; the overlay must mask itself out of
the next capture or the tool OCRs its own output. Lighter
alternatives: owocr (GPL-3.0) fronting a translator, or
Interpreter (MeikiOCR + Sugoi V4) for retro/pixel-font games.
Latency budget: sub-second region OCR + sub-second local
translation suits click-to-advance dialogue and menus; **do not
promise overlay translation for timed/action HUD text**. For
Unity rendered-as-text strings, XUnity.AutoTranslator (MIT)
hooks the text components directly and is tried *before* any OCR
overlay — it is not OCR and cannot read texture-baked text,
which is exactly the residue this section exists for.

## 7. Licence traps — the exclusion list

Audit the chain per configuration: app licence ≠ model licence ≠
font licence. Named exclusions (RECORD §1.5):

- **NLLB-200 weights — CC-BY-NC 4.0: EXCLUDED** as a translation
  engine (and a worse JA→EN choice than the local specialists
  anyway).
- **Qwen-Image inpainting — research/evaluation only: EXCLUDED**
  from pipeline stages.
- **Koharu's manga-ocr-ar-experimental OCR option — CC BY-NC-SA
  4.0: EXCLUDED option** (Koharu itself, MIT/Apache-2.0, is a
  fine first-pass editor with LaMa + the clean OCR options).
- **Commercial comic fonts (Wild Words / Anime Ace):** operator
  supplies a licensed file; nothing ships bundled.
- **Comic Text Detector — GPL-3.0:** external command only,
  never vendored or linked.
- **Sugoi V4 / Sakura-GalTransl / VNTL GGUFs:** operator-supplied
  local commands/models only — Sugoi's standalone terms are
  unverified; never bundled or redistributed by the tooling.
- Whole-image editors for the human pass: Koharu
  (MIT/Apache-2.0), manga-image-translator (GPL-3.0, headless
  batch), BallonsTranslator (GPL-3.0, the fix-up editor) — all
  local; Comic Translate's main path depends on paid cloud APIs,
  so it is optional-only, never the backbone.

## 8. Failure modes that stay manual

- Text integrated into artwork; SFX lettering (§6).
- OCR hallucination without the §2.2 gate.
- Reading-order errors (§2.1) — silent, check at review.
- Context loss: names, register, honorifics drift when lines are
  translated in isolation — mitigated by glossary + whole-scene
  batches, not solved.
- Hooking tools may be blocked or flagged in online/protected
  games — OCR-region mode is the safe fallback there.
- Keep the per-texture sidecar (source text, translation, box,
  confidence, sha256) — it is the glossary/QA record and makes a
  second pass cheap.

## Sources

- `~/workspace/research_notes/image-text-translation-research-20261212-0024/report.md`
  — OCR engine table, whole-image tools, inpainting,
  re-typesetting, runtime overlays, local engines, licence traps.
- `~/workspace/localization-tooling-20261211/RECORD.md` §1.2,
  §1.3, §1.5 — the ardor tool surface, the hallucination gate,
  the licence fencing this skill's procedures follow.
- `~/workspace/papakatsu-english-20261211/REPORT.md` §2d, §6 —
  the worked census finding (one text-bearing artwork) and the
  texture-override delivery this skill generalizes.

## Guardrails

- Preconditions: a localization census has found image-carried text, and the per-image route (baked pipeline vs overlay) is decided per image.
- Forbidden: trusting OCR output past the hallucination gate; baking text that the licence exclusion list bars; re-typesetting against the stated rules (including the vertical-text reading-order trap).
- Stop conditions: an image's status stays needs_review until its review pass clears it — it does not ship on pipeline completion alone.
- Owner escalation: licence-trap exclusions and any needs_review override are the Owner's rulings.

## Outputs

- Artefacts and homes: the re-typeset images or texture overrides in the title workspace of record, with the per-image pipeline status ledger.
- Verification: the OCR hallucination gate and a human review pass per image; status reconciles against the census count of image-carried text.
- Failure output: an image that cannot be baked is demoted to the runtime-overlay route and recorded as such — never silently dropped.
