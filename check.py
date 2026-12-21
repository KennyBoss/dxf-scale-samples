"""Quick check of the two supplied ASCII DXF R12 samples, using only Python 3."""
from pathlib import Path
import math
import sys


def segments(source):
    raw = source.read_text(encoding="ascii").splitlines()
    if len(raw) % 2:
        raise ValueError("Missing DXF code or value")
    fields = iter(zip(raw[::2], raw[1::2]))
    if (2, "ENTITIES") not in ((int(c), v.strip()) for c, v in fields):
        raise ValueError("Missing ENTITIES section")
    line = None
    for code, value in fields:
        code, value = int(code), value.strip()
        if code == 0:
            if line is not None:
                if line.get(8) != "TRACE":
                    raise ValueError("Expected layer TRACE")
                coords = tuple(float(line[c]) for c in (10, 20, 11, 21))
                if not all(math.isfinite(x) for x in coords):
                    raise ValueError("Invalid coordinate")
                yield coords
            if value == "ENDSEC":
                return
            if value != "LINE":
                raise ValueError("Expected only LINE entities")
            line = {}
        elif line is not None:
            line[code] = value
    raise ValueError("Incomplete ENTITIES section")


def check(path, name):
    lines = list(segments(path))
    if not lines:
        raise ValueError("No line segments")
    xs = [line[i] for line in lines for i in (0, 2)]
    ys = [line[i] for line in lines for i in (1, 3)]
    envelope = (max(xs) - min(xs), max(ys) - min(ys))
    if name == 'plate':
        expected = 36, 100, 52
        bottom = max(abs(x1-x2) for x1,y1,x2,y2 in lines if y1 == y2 == min(ys))
        measured = bottom
        reference = 99.8
        label = 'bottom edge'
    else:
        expected = 635, 11690, 6530
        # The longest vertical segment is the outside wall on the right.
        walls = sorted(((abs(y1-y2), x1) for x1,y1,x2,y2 in lines if x1 == x2), reverse=True)
        measured = abs(walls[0][1] - walls[1][1])
        reference = 10200
        label = 'horizontal wall spacing'
    print(f'{name} | {len(lines)} lines | geometric extents {envelope[0]:g} x {envelope[1]:g} mm | {label} {measured:g} mm')
    if len(lines) != expected[0] or not all(math.isclose(a,b,abs_tol=1e-5,rel_tol=0) for a,b in
                                            zip((*envelope,measured),(*expected[1:],reference))):
        raise ValueError(f'Expected {expected[0]} lines, {expected[1]} x {expected[2]} mm and {label} {reference} mm')


if __name__ == "__main__":
    try:
        for filename, name in [('02_plate.dxf','plate'), ('01_plan.dxf','plan')]:
            check(Path(__file__).with_name(filename), name)
    except (ValueError, KeyError, IndexError, OSError) as exc:
        sys.exit(f'Check failed ({filename}). {exc}')
    print('Sample measurements match.')
