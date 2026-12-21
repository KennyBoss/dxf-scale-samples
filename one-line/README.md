[По-русски](README.ru.md) · [DXF scale samples](../README.md)

# How to trace a single line from a PNG

[Watch the one-minute lesson in Russian](https://youtu.be/QiQ9Ojz8yoY) · [Download the practice ZIP, 114 KB](https://github.com/KennyBoss/dxf-scale-samples/archive/c7fdc19e399146033ac4f4dde16b46760f54743a.zip)

[Compare both drawings in your browser](https://kendev.ru/en/png-to-svg/?utm_source=github). Switch between thresholds 150 and 220 and check which gap stays open.

Extract the ZIP and open the `one-line` folder for the two original PNGs and four SVG results.

Save one of these two drawings and open it in [Plan to Lines](https://plan-v-linii.singlemole128.chatgpt.site/en/?utm_source=other&utm_campaign=double_line). You can trace and download one SVG at a time for free. Your browser processes the image locally.

| Gray center | White gap |
| --- | --- |
| [![A stroke with a light gray center](fade.png)](fade.png) | [![Separate strokes with a white gap](gap.png)](gap.png) |
| [Download fade.png](fade.png) | [Download gap.png](gap.png) |

1. Open **fade.png**. Show only the vector lines. Leave simplification at 1.2 and minimum stroke length at 5.
2. Try a brightness threshold of 150. You should see two separate lines. Raise it to 220. The stroke now traces as one line.
3. Open **gap.png** and repeat the test. The gap stays open at both settings.

## Why this happens

The trace includes pixels darker than the threshold. In the first drawing, the gray center has a brightness of 190. It counts as background at 190 and as part of the stroke at 191. The white gap in the other drawing has a brightness of 255.

| Input | Threshold 150 | Threshold 220 |
| --- | --- | --- |
| Gray center | [2 polylines, 49 segments](fade150.svg) | [1 polyline, 27 segments](fade220.svg) |
| White gap | [2 polylines, 50 segments](gap150.svg) | [2 polylines, 55 segments](gap220.svg) |

The count below the drawing is the number of segments. A single SVG polyline can contain many segments.

**Before exporting**, compare the trace with the source image and inspect small gaps. Raising the threshold too far can merge separate strokes on a gray background. Both PNGs are synthetic. Choose the threshold for each scan individually.
