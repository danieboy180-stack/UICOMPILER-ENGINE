# ui-samples / 61e5bc11cfcb (task_home, 2026-11-27)

The screenshot is NOT stored in this folder. It is a crop of one phone screen out of a multi-phone design mockup that the owner uploaded in chat; that original (`5120e55b134fa99f7bcf2ba4257ec0ef.jpg`, sha256 `86d131327586eafb4e817610a4a199457c7dd4e2be46caf2853553b280f3a7c8`, 736 x 552 px) is not stored in this repository. The crop's hash below identifies the exact image the bundles were extracted from.

**Bundles:** `layer12_bundle.raw.txt` and `layer342_bundle.raw.txt` are not committed in this folder yet. `python tools/author/build.py --src-dir <folder holding the original upload>` writes both here, byte for byte, from `tools/author/spec_task_home.py`.

| field | value |
|---|---|
| crop box in the original | x 278-458, y 121-509 (one phone screen, bezel excluded; rounded screen corners may still show a little bezel) |
| crop sha256 (PNG, Pillow 13.0.0) | `61e5bc11cfcb1943553804de0214c89f74182e83149ed2d8e7dafbc925e3ed4b` |
| size | 180 x 388 px |
| project (group for splits) | `ui-samples` |
| content | light mobile task overview screen: greeting header with avatar and two circular buttons, large 'Overview of your activities' heading, filter chips, task card with priority chips and avatars, week productivity chart, premium upgrade card, dark floating tab bar |
| objects extracted | 42 (lowest confidence 0.55: `text_8`; below 0.60: text_8) |

## How it was extracted
By Claude, following `prompts/ui_god_l12_fused_v1_1.md`, `prompts/ui_god_l342_fused_v1_1.md` and `prompts/ADDENDUM_v1_2.md`. Object boxes were read by hand from zoomed, gridded views of the screenshot and checked against an overlay of every box on the image (`tools/author/spec_task_home.py`). `tools/author/gen.py` then compiled those boxes into the full Layer 1+2 and Layer 3/4.1/4.2 JSON: geometry is percent of the crop, colors are sampled from pixels (JPEG source, so within a couple of levels), contrast ratios are computed, and Layer 2 regions and layouts are derived from the measured boxes. Bundles are minified JSON. The build is deterministic (identical output under different Python hash seeds).

## Quality caveats
- Source is a small, low-resolution mockup (180 px wide screen). Small grey text and icons are at the edge of legibility, so many confidences are 0.5-0.85, not the 0.9+ of a full-resolution screenshot.
- Text that could not be read reliably is `null` with confidence capped by rule, or recorded as visible with a low confidence, not guessed.
- Source is a third-party design showcase, not a production app screen.

## Result
- `uic lint`: 0 errors, 0 warnings on both bundles.
- Strict pipeline (`uic run` twice): pass.
- Dataset export of the 14 ui-samples built so far (`--require-source`): 14 rows, train split, quarantine empty, `uic verify` clean.
- Rebuilding the bundles from `tools/author` reproduced them byte for byte across different Python hash seeds.

## Reproduce
```
python tools/author/build.py --src-dir <folder holding 5120e55b134fa99f7bcf2ba4257ec0ef.jpg>
python -m uic run --root . --source Images/task_home.png --project ui-samples --l12 bundles/ui-samples/61e5bc11cfcb/layer12_bundle.raw.txt
python -m uic run --root . --l342 bundles/ui-samples/61e5bc11cfcb/layer342_bundle.raw.txt
```
`build.py` writes the crop to `Images/task_home.png`. The crop is only byte-identical (same sha256) with the same Pillow version; otherwise `uic run` will record a source-hash mismatch.
