"""Reference implementation of same-column inspection for line-scanned periodic rolls.

The modules follow the companion IEEE Access manuscript
"Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls":

* dual_queue.registration   -- Section IV-A, Eq. (1): registration, level scaling, same-column repeat bank.
* dual_queue.same_column    -- Algorithm 1: matched and reassigned score references, paired scan test.
* dual_queue.block_rank     -- Section V-A, Fig. 5: raw scores on other detectors, same coordinate on all targets.
* dual_queue.pixel_residual -- Appendix A, Eqs. (7)-(10): pixel residual queue D and tail calibration.
* dual_queue.local_feature  -- Appendix B, Eq. (11): local feature reference queue LF.
* dual_queue.allocation     -- Section IV-D, Eq. (3) and Supplement S5a: tail summation, peaks, dual-queue merge, matching.
* dual_queue.qualification  -- Sections IV-B and V, Eqs. (2), (4)-(6), Supplement S5d: score subtraction, Q1, Q2 and the P1 contrast ladder.
* dual_queue.public_eval    -- Section VII-B: public pixel analogue, DoG and realized-rate evaluation.
* dual_queue.synthetic      -- synthetic periodic line-scan roll used by the demo and the tests.
"""

__version__ = "1.0.0"

from .registration import BlockRecord, RepeatBankIndex, register_group, signed_offsets  # noqa: F401
from .pixel_residual import TailCalibration, PixelResidualScorer  # noqa: F401
from .allocation import local_maxima, peak_table, merge_queues, fixed_cut_queue, exact_budget_queue  # noqa: F401
