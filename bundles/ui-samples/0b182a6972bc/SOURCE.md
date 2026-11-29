# ui-samples / 0b182a6972bc (fit_home, 2026-11-27)

The screenshot is NOT stored in this folder. It is a crop of one phone screen out of a multi-phone design mockup that the owner uploaded; the uploaded original is `7bab08dbe1c118afa4bcf25436323fda.jpg` (in `_inbox/` on branch `inbox-001`). The crop's hash below identifies the exact image the bundles were extracted from.

**Bundles:** `layer12_bundle.raw.txt` and `layer342_bundle.raw.txt` are not committed in this folder yet. `python tools/author/build.py --src-dir _inbox` writes both here, byte for byte, from `tools/author/spec_fit_home.py`.

| field | value |
|---|---|
| source file | `7bab08dbe1c118afa4bcf25436323fda.jpg` (original upload, sha256 `348057d5526a98dd4018a1796e26b18f64108910d0c9d47c915b1cf3b64c6e8c`, 736 x 920 px) |
| crop box in the original | x 53-343, y 144-776 (one phone screen, bezel excluded; rounded screen corners still show a little bezel) |
| crop sha256 (PNG, Pillow 13.0.0) | `0b182a6972bc7431799a02ba546e03299e81281f5982e0d1df7531e6b9f5cad3` |
| size | 290 x 632 px |
| project (group for splits) | `ui-samples` |
| content | light mobile home screen of a nutrition tracker: greeting header with avatar and two circular buttons, lime weekly-progress card with ring, steps and water cards, August 2025 week strip with the 10th selected, two meal cards, bottom tab bar with a centre scan button |
| objects extracted | 65 (lowest confidence 0.8: `other_0`) |

## How it was extracted
By Claude, following `prompts/ui_god_l12_fused_v1_1.md`, `prompts/ui_god_l342_fused_v1_1.md` and `prompts/ADDENDUM_v1_2.md`. Object boxes were read by hand from zoomed, gridded views of the screenshot and checked against an overlay of every box on the image (`tools/author/spec_fit_home.py`). `tools/author/gen.py` then compiled those boxes into the full Layer 1+2 and Layer 3/4.1/4.2 JSON: geometry is percent of the crop, colors are sampled from pixels (JPEG source, so within a couple of levels), contrast ratios are computed, and Layer 2 regions and layouts are derived from the measured boxes. Bundles are minified JSON. The build is deterministic (identical output under different Python hash seeds).

## Quality caveats
- Source is a small, low-resolution mockup (290 px wide screen). Small grey text and icons are at the edge of legibility, so many confidences are 0.55-0.85, not the 0.9+ of a full-resolution screenshot.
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
python -m uic run --root . --source Images/fit_home.png --project ui-samples --l12 bundles/ui-samples/0b182a6972bc/layer12_bundle.raw.txt
python -m uic run --root . --l342 bundles/ui-samples/0b182a6972bc/layer342_bundle.raw.txt
```
`build.py` writes the crop to `Images/fit_home.png`. The crop is only byte-identical (same sha256) with the same Pillow version; otherwise `uic run` will record a source-hash mismatch.
