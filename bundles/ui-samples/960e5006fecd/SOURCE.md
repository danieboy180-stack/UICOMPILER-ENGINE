# ui-samples / 960e5006fecd (bank_transfer, 2026-11-27)

The screenshot is NOT stored in this folder. It is a crop of one phone screen out of a multi-phone design mockup that the owner uploaded in chat; that original (`a3283cea15e4ac40897e745b1c7f3f82.jpg`, sha256 `4a8b496a4a6024abe122487d90fdc8a9c3f2a8ce36cbd969574f9633450f6284`, 736 x 556 px) is not stored in this repository. The crop's hash below identifies the exact image the bundles were extracted from.

**Bundles:** `layer12_bundle.raw.txt` and `layer342_bundle.raw.txt` are not committed in this folder yet. `python tools/author/build.py --src-dir <folder holding the original upload>` writes both here, byte for byte, from `tools/author/spec_bank_transfer.py`.

| field | value |
|---|---|
| crop box in the original | x 504-684, y 110-496 (one phone screen, bezel excluded; rounded screen corners may still show a little bezel) |
| crop sha256 (PNG, Pillow 13.0.0) | `960e5006fecd126093e886cab99abbfd28e426b6f963f59b7d1be791c172e131` |
| size | 180 x 386 px |
| project (group for splits) | `ui-samples` |
| content | light mobile transfer screen: back and title header, destination and account-number form card, yellow Continue button, last-transfer avatar row, transfer-list bottom sheet with tabs, search field and contact rows |
| objects extracted | 48 (lowest confidence 0.5: `text_14`; below 0.60: text_14, text_17, avatar_6, text_19, text_21, icon_7) |

## How it was extracted
By Claude, following `prompts/ui_god_l12_fused_v1_1.md`, `prompts/ui_god_l342_fused_v1_1.md` and `prompts/ADDENDUM_v1_2.md`. Object boxes were read by hand from zoomed, gridded views of the screenshot and checked against an overlay of every box on the image (`tools/author/spec_bank_transfer.py`). `tools/author/gen.py` then compiled those boxes into the full Layer 1+2 and Layer 3/4.1/4.2 JSON: geometry is percent of the crop, colors are sampled from pixels (JPEG source, so within a couple of levels), contrast ratios are computed, and Layer 2 regions and layouts are derived from the measured boxes. Bundles are minified JSON. The build is deterministic (identical output under different Python hash seeds).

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
python tools/author/build.py --src-dir <folder holding a3283cea15e4ac40897e745b1c7f3f82.jpg>
python -m uic run --root . --source Images/bank_transfer.png --project ui-samples --l12 bundles/ui-samples/960e5006fecd/layer12_bundle.raw.txt
python -m uic run --root . --l342 bundles/ui-samples/960e5006fecd/layer342_bundle.raw.txt
```
`build.py` writes the crop to `Images/bank_transfer.png`. The crop is only byte-identical (same sha256) with the same Pillow version; otherwise `uic run` will record a source-hash mismatch.
