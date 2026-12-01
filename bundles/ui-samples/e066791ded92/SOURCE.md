# ui-samples / e066791ded92 (task_splash, 2026-11-27)

The screenshot is NOT stored in this folder. It is a crop of one phone screen out of a multi-phone design mockup that the owner uploaded in chat; that original (`5120e55b134fa99f7bcf2ba4257ec0ef.jpg`, sha256 `86d131327586eafb4e817610a4a199457c7dd4e2be46caf2853553b280f3a7c8`, 736 x 552 px) is not stored in this repository. The crop's hash below identifies the exact image the bundles were extracted from.

**Bundles:** `layer12_bundle.raw.txt` and `layer342_bundle.raw.txt` are not committed in this folder yet. `python tools/author/build.py --src-dir <folder holding the original upload>` writes both here, byte for byte, from `tools/author/spec_task_splash.py`.

| field | value |
|---|---|
| crop box in the original | x 67-246, y 35-422 (one phone screen, bezel excluded; rounded screen corners may still show a little bezel) |
| crop sha256 (PNG, Pillow 13.0.0) | `e066791ded92f8ccaf2cfa17b3df4962c9e66cebbf651e8fd8130c661a940253` |
| size | 179 x 387 px |
| project (group for splits) | `ui-samples` |
| content | blue mobile splash screen of a task-management app: SmartTasker logo, tilted white card with a check badge, translucent info card, lime 'Try it for Free' card, two partly visible bottom cards |
| objects extracted | 19 (lowest confidence 0.7: `icon_2`) |

## How it was extracted
By Claude, following `prompts/ui_god_l12_fused_v1_1.md`, `prompts/ui_god_l342_fused_v1_1.md` and `prompts/ADDENDUM_v1_2.md`. Object boxes were read by hand from zoomed, gridded views of the screenshot and checked against an overlay of every box on the image (`tools/author/spec_task_splash.py`). `tools/author/gen.py` then compiled those boxes into the full Layer 1+2 and Layer 3/4.1/4.2 JSON: geometry is percent of the crop, colors are sampled from pixels (JPEG source, so within a couple of levels), contrast ratios are computed, and Layer 2 regions and layouts are derived from the measured boxes. Bundles are minified JSON. The build is deterministic (identical output under different Python hash seeds).

## Quality caveats
- Source is a small, low-resolution mockup (179 px wide screen). Small grey text and icons are at the edge of legibility, so many confidences are 0.5-0.85, not the 0.9+ of a full-resolution screenshot.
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
python -m uic run --root . --source Images/task_splash.png --project ui-samples --l12 bundles/ui-samples/e066791ded92/layer12_bundle.raw.txt
python -m uic run --root . --l342 bundles/ui-samples/e066791ded92/layer342_bundle.raw.txt
```
`build.py` writes the crop to `Images/task_splash.png`. The crop is only byte-identical (same sha256) with the same Pillow version; otherwise `uic run` will record a source-hash mismatch.
