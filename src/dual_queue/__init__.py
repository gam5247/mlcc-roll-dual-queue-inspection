"""Reference implementation of same-column inspection for line-scanned periodic rolls.

The modules follow the companion IEEE Access manuscript
"Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls":

* dual_queue.registration   -- Section IV-A, Eq. (1): registration, level scaling, same-column repeat bank.
* dual_queue.pixel_residual -- Section IV-B, Eqs. (2)-(5): pixel residual queue D and tail calibration.
* dual_queue.local_feature  -- Section IV-C, Eq. (6): local feature reference queue LF.
* dual_queue.allocation     -- Section IV-E, Eqs. (8)-(11): tail summation, peaks, dual-queue merge, matching.
* dual_queue.qualification  -- Sections IV-D and V, Eqs. (7), (12)-(15): score subtraction, Q1, Q2 and the P1 contrast ladder.
* dual_queue.public_eval    -- Section VI-E: public pixel analogue, DoG and realized-rate evaluation.
* dual_queue.synthetic      -- synthetic periodic line-scan roll used by the demo and the tests.
"""

__version__ = "1.0.0"

from .registration import BlockRecord, RepeatBankIndex, register_group, signed_offsets  # noqa: F401
from .pixel_residual import TailCalibration, PixelResidualScorer  # noqa: F401
from .allocation import local_maxima, peak_table, merge_queues, fixed_cut_queue, exact_budget_queue  # noqa: F401
