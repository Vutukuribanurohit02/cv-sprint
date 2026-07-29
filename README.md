# cv-sprint

Computer vision fundamentals, built toward FPGA-accelerated vision.
Day 1: thresholding, and why the obvious method fails.

## The experiment

Three synthetic test pages (`make_test_images.py`), then four processing
paths compared on each (`week1_threshold.py`):

| method | how the threshold is chosen |
|---|---|
| fixed | one hardcoded value for the whole image |
| Otsu | one value, picked from the intensity histogram |
| adaptive | a different value per 11x11 neighbourhood |

### Result: global thresholding fails under uneven lighting

`shadow.jpg` is a page with a left-to-right brightness gradient falling to
35% at the right edge. Background there measures ~82, below any sensible
global threshold, so the right third of the page is destroyed - paper and
text alike.

Fixed (t=127) blacks out from ~71% across. Otsu picks t=137 and blacks out
from ~64% - worse than the hardcoded value, because a smooth gradient
smears the histogram peaks together and Otsu assumes they are separable.
Automatic is not the same as correct.

Adaptive produces no dead region at all.

Both boundaries are predictable on paper: background brightness at fraction
p across is 235 * (1 - 0.65p); solve for each threshold and you get 0.71 and
0.64. Measured pixel means match to within JPEG rounding.

## Performance (640x480, `bench.py`)

| stage | ms/frame | fps ceiling |
|---|---|---|
| Gaussian blur + adaptive | 1.039 | 962 |
| adaptive only | 0.738 | 1355 |
| fixed only | 0.023 | 43420 |

Live capture (`live_threshold.py`) runs at 29.8 fps - camera-limited, not
compute-limited. Processing uses 1.04 ms of a 33.6 ms frame budget, about 3%
utilisation.

Two things fall out. Robustness costs 32x: adaptive at 0.738 ms against
0.023 ms for fixed. And blur is a third of the pipeline (0.30 ms), so noise
suppression is not free.

## Why this leads to FPGA

The software ceiling is high, so the case for hardware is not throughput.
It is latency (processing at pixel clock as data streams past, with no frame
buffered), determinism (no scheduler jitter), power, and freeing the CPU.
Coming later: the same operations as a streaming Verilog pipeline on a
Nexys 4 DDR, ported to Quartus/Intel.

## Files

- `make_test_images.py` - generates the three test cases with numpy
- `week1_threshold.py` - load, grayscale, four threshold methods
- `live_threshold.py` - live camera; keys 1-4 switch mode, `[` `]` tune, `s` saves
- `bench.py` - per-stage timing

Built with OpenCV 5.0 / numpy 2.5 / Python 3.12.
