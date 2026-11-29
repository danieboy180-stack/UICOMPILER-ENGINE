# ui-samples / a25436f9c903 (fin_home, 2026-11-27)

The screenshot is NOT stored in this folder. It is a crop of one phone screen out of a multi-phone design mockup that the owner uploaded; the uploaded original is `d3b8c644536c8ae8aada624e21b24179.jpg` (in `_inbox/` on branch `inbox-001`). The crop's hash below identifies the exact image the bundles were extracted from.

**Bundles:** `layer12_bundle.raw.txt` and `layer342_bundle.raw.txt` are not committed in this folder yet. `python tools/author/build.py --src-dir _inbox` writes both here, byte for byte, from `tools/author/spec_fin_home.py`.

| field | value |
|---|---|
| source file | `d3b8c644536c8ae8aada624e21b24179.jpg` (original upload, sha256 `6b905e86f68ecd8c477eef4d084efa334863cce2974fb4f760e3b6c7a849629f`, 736 x 552 px) |
| crop box in the original | x 281-453, y 74-441 (one phone screen, bezel excluded; rounded screen corners still show a little bezel) |
| crop sha256 (PNG, Pillow 13.0.0) | `a25436f9c903b023784679fa0a7ead1c4b00014dee23a268380b0699e9b31c07` |
| size | 172 x 367 px |
| project (group for splits) | `ui-samples` |
| content | light mobile banking home screen: welcome header with bell button, dark payment card with balance and a lime contactless pill, four quick-action circles, a five-contact quick-send strip, a recent-activity list and a dark floating navigation pill overlapping the list |
| objects extracted | 67 (lowest confidence 0.5: `icon_12`; below 0.60: text_18, icon_12, text_30) |

## How it was extracted
By Claude, following `prompts/ui_god_l12_fused_v1_1.md`, `prompts/ui_god_l342_fused_v1_1.md` and `prompts/ADDENDUM_v1_2.md`. Object boxes were read by hand from zoomed, gridded views of the screenshot and checked against an overlay of every box on the image (`tools/author/spec_fin_home.py`). `tools/author/gen.py` then compiled those boxes into the full Layer 1+2 and Layer 3/4.1/4.2 JSON: geometry is percent of the crop, colors are sampled from pixels (JPEG source, so within a couple of levels), contrast ratios are computed, and Layer 2 regions and layouts are derived from the measured boxes. Bundles are minified JSON. The build is deterministic (identical output under different Python hash seeds).

## Quality caveats
- Source is a small, low-resolution mockup (172 px wide screen). Small grey text and icons are at the edge of legibility, so many confidences are 0.55-0.85, not the 0.9+ of a full-resolution screenshot.
- Text that could not be read reliably is `null` with confidence capped by rule, not guessed.
- Source is a third-party design showcase, not a production app screen.

## Result
- `uic lint`: 0 errors, 0 warnings on both bundles.
- Strict pipeline (`uic run` twice): pass.
- Dataset export of all five ui-samples from this batch (`--require-source`): 5 rows, train split, quarantine empty, `uic verify` clean.
- Rebuilding the bundles from `tools/author` in a fresh checkout reproduced them byte for byte.

## Reproduce
```
python tools/author/build.py --src-dir _inbox
python -m uic run --root . --source Images/fin_home.png --project ui-samples --l12 bundles/ui-samples/a25436f9c903/layer12_bundle.raw.txt
python -m uic run --root . --l342 bundles/ui-samples/a25436f9c903/layer342_bundle.raw.txt
```
`build.py` writes the crop to `Images/fin_home.png`. The crop is only byte-identical (same sha256) with the same Pillow version; otherwise `uic run` will record a source-hash mismatch.
