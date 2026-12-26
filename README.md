[По-русски](README.ru.md) · KenDev · [PNG to SVG lesson with two practice images](one-line/README.md)

# Check DXF scale with two reference measurements

[Download all practice files as a ZIP](https://github.com/KennyBoss/dxf-scale-samples/archive/refs/heads/main.zip) · [One-minute video on double lines in SVG, in Russian](https://youtu.be/QiQ9Ojz8yoY)

[Open the plate JPG in the converter](https://kendev.ru/en/?utm_source=github&example=plate#start). Reduce the minimum stroke length from 5 pixels to 4. Look where the horizontal line meets the circle, then [compare the two DXF files](https://kendev.ru/en/jpg-to-dxf/?utm_source=github).

Open the [sample plate](02_plate.dxf) in your CAD application. Choose millimeters on import, turn on endpoint snapping and zoom to extents. All lines are on the **TRACE** layer.

## 1. Why the same plate measures both 100 and 99.8 mm

![Endpoint pairs for the horizontal span, overall height and bottom edge](plate-mm.svg)

1. Find the horizontal line through the circle. The distance between its outermost endpoints along X should be **100 mm**.
2. Check the overall height. The difference between the highest and lowest Y coordinates should be **52 mm**.
3. Select just the bottom edge. It measures **99.8 mm**. One endpoint shifted by a single pixel during tracing. On this sheet, one pixel represents 0.2 mm.

If the width matches but the height is way off, check the aspect ratio of your scan. A single scale factor cannot correct perspective. Redraw any circle that needs an exact radius. This one consists of 26 straight segments.

[Source JPG](plate.jpg) · [Traced SVG](02_plate.svg) · [Traced DXF](02_plate.dxf)

## 2. What a one-pixel difference means on a floor plan

![Distance between the outer walls and length of the right-hand vertical line](plan-mm.svg)

Measure the horizontal distance between the outside faces of the vertical walls at the green dots. It should be **10,200 mm**. Then select the long vertical line on the right. It measures **5,090 mm**. The rectangle in the original drawing is 510 pixels tall, giving a target length of 5,100 mm. Here, each pixel represents 10 mm.

[Source PNG](plan.png) · [Traced SVG](01_plan.svg) · [Traced DXF](01_plan.dxf)

[Calculate the effect of a one-pixel error](https://kendev.ru/en/dxf-scale/?utm_source=github#calculator). On this plan, shifting the second mark one pixel to the right shortens the 10,200 mm span by 29.48 mm with a 345 px reference, or 9.99 mm with a 1,020 px reference.

## How to read the batch report

[Report.csv](Report.csv) gives the full image dimensions, including margins. The geometry bounds include every line on TRACE, even grid marks and extension lines.

| Sheet | Image size in mm | Geometry bounds in mm | Lines |
| --- | ---: | ---: | ---: |
| Plate | 140 × 72 | 100 × 52 | 36 |
| Floor plan | 12,800 × 7,200 | 11,690 × 6,530 | 635 |

Both drawings are synthetic examples. Plan to Lines Pro 1.0 traced them with separate scales and the same settings for both images. The brightness threshold was 150, the minimum stroke length was 5 pixels and simplification was 1.2. The DXF R12 files contain LINE entities. The tool does not recover text, dimensions or original CAD layers. Check geometry before reuse. These samples are for practice only. Do not use them for construction or fabrication.

**Optional check.** Run `python3 check.py` from the extracted directory to check selected distances and line counts in these two files. The script runs offline with the Python standard library. No CAD installation is required.

## Try your own scan

[Inspect a 30-drawing batch before you buy](https://kendev.ru/en/png-to-dxf/?utm_source=github). The free ZIP includes an SVG and a DXF for each sheet, plus one CSV report. These 30 examples use pixel coordinates. Use the two drawings above to check dimensions in millimeters.

[Trace a scan and download SVG for free](https://kendev.ru/en/?utm_source=github#start). Your browser processes the image locally.

[Plan to Lines Pro for desktop](https://app.lava.top/products/c2c5a6ec-cf20-4014-a1ed-f8f6db097c9f) costs 990 RUB once. It works offline, lets you set the scale for each sheet and exports DXF, SVG and a CSV report together in one ZIP. Each batch can include up to 30 PNG, JPG or WebP images, up to 20 MB each and 160 MB in total.
