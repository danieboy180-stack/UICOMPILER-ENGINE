# ui-samples / 7a16cf4e7cf8 (inv_summary, 2026-11-27)

The screenshot is NOT stored in this folder. It is a crop of one phone screen out of a multi-phone design mockup that the owner uploaded in chat; that original (`a6b362ee4bbeaa453f1ac29775546369.jpg`, sha256 `039e52cc00e7fb741cf5d670ee319f2275dce8aa0796baa9b41dc662ac29895d`, 736 x 552 px) is not stored in this repository. The crop's hash below identifies the exact image the bundles were extracted from.

**Bundles:** `layer12_bundle.raw.txt` and `layer342_bundle.raw.txt` are not committed in this folder yet. `python tools/author/build.py --src-dir <folder holding the original upload>` writes both here, byte for byte, from `tools/author/spec_inv_summary.py`.

| field | value |
|---|---|
| crop box in the original | x 270-466, y 57-497 (one phone screen, bezel excluded; rounded screen corners may still show a little bezel) |
| crop sha256 (PNG, Pillow 13.0.0) | `7a16cf4e7cf8d3997282869b778c5d6994f20e376bdca1194076b6bc34606681` |
| size | 196 x 440 px |
| project (group for splits) | `ui-samples` |
| content | light mobile investing summary: greeting with bell and avatar, dark portfolio card with a lime header, two market metric cards, a news card, bottom tab bar with a raised centre button |
| objects extracted | 42 (lowest confidence 0.65: `text_1`) |

## How it was extracted
By Claude, following `prompts/ui_god_l12_fused_v1_1.md`, `prompts/ui_god_l342_fused_v1_1.md` and `prompts/ADDENDUM_v1_2.md`. Object boxes were read by hand from zoomed, gridded views of the screenshot and checked against an overlay of every box on the image (`tools/author/spec_inv_summary.py`). `tools/author/gen.py` then compiled those boxes into the full Layer 1+2 and Layer 3/4.1/4.2 JSON: geometry is percent of the crop, colors are sampled from pixels (JPEG source, so within a couple of levels), contrast ratios are computed, and Layer 2 regions and layouts are derived from the measured boxes. Bundles are minified JSON. The build is deterministic (identical output under different Python hash seeds).

## Quality caveats
- Source is a small, low-resolution mockup (196 px wide screen). Small grey text and icons are at the edge of legibility, so many confidences are 0.5-0.85, not the 0.9+ of a full-resolution screenshot.
- Text that could not be read reliably is `null` with confidence capped by rule, or recorded as visible with a low confidence, not guessed.
- Source is a third-party design showcase, not a production app screen.

## Result
- `uic lint`: 0 errors, 0 warnings on both bundles.
- Strict pipeline (`uic run` twice): pass.
- Dataset export of the 14 ui-samples built so far (`--require-source`): 14 rows, train split, quarantine empty, `uic verify` clean.
- Rebuilding the bundles from `tools/author` reproduced them byte for byte across different Python hash seeds.

## Reproduce
```
python tools/author/build.py --src-dir <folder holding a6b362ee4bbeaa453f1ac29775546369.jpg>
python -m uic run --root . --source Images/inv_summary.png --project ui-samples --l12 bundles/ui-samples/7a16cf4e7cf8/layer12_bundle.raw.txt
python -m uic run --root . --l342 bundles/ui-samples/7a16cf4e7cf8/layer342_bundle.raw.txt
```
`build.py` writes the crop to `Images/inv_summary.png`. The crop is only byte-identical (same sha256) with the same Pillow version; otherwise `uic run` will record a source-hash mismatch.
