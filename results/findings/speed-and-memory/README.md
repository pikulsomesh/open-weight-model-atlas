# Speed and memory

## Found

- **Predicted speed.** Median error on runs left out of the fit: CPU 17.2% (918 runs; the 80% range covers 80.8%), Mac 3.6%, NVIDIA GPU 3.7%, Raspberry Pi 5 10.4%, phone 1.7% (one phone, four speeds), Jetson 29.3%. Mac and GPU rest on published timings of one 7B model.
- **Most of the CPU error is the mix of processors GitHub assigns.** With the processor known, the error is 5.5 to 7.2%.
- **Memory.** After correcting the test, 3 of 36 files needed more memory than estimated, by at most 0.67 GB. The median file needs 79% of the estimate. The first reading, 16 of 36, came from a test option that keeps a second copy of the context. The correction was calculated, not measured again.
- **An old formula made mixture-of-experts models about three times too slow.** Fixed by counting active weights only.

## A labelling error we found and fixed

Some models stored in 16 bits ran in 16 bits but were labelled 32-bit: at least 329 rows from 113 models. We timed seven of them both ways (`precision_check_run50954512762.csv`). The 16-bit run took between 0.19 and 3.7 times the 32-bit speed, depending on the processor, so the label mattered. These speeds are withheld from the atlas until they are measured again. In December 2026 we measured 106 of the 117 models in the list again in 32-bit, and 181 of the 238 models whose precision was not logged (median change: none). Lists: `bench/half_precision_runs.csv`, `bench/unlogged_precision_models.csv`.

## Files

The predictor is `pipeline/speed_model.py`, its fit `bench/calibration/speed_model.json`. Memory records: [runs/memory-check](../../runs/memory-check/).
