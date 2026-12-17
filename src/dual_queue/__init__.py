"""Reference implementation of same-column inspection for line-scanned periodic rolls.

The modules follow the companion IEEE Access manuscript
"Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls":

* dual_queue.registration   -- Section IV-A, Eq. (1): registration, level scaling, same-column repeat bank.
* dual_queue.same_column    -- Algorithm 1: matched and reassigned score references, paired scan test.
* dual_queue.block_rank     -- Section VI-B, Fig. 5: raw scores on other detectors, same coordinate on all targets.
* dual_queue.pixel_residual -- Eq. (1) and Supplement S1b: pixel residual control D and tail calibration.
* dual_queue.local_feature  -- Supplement S1b: local feature control LF.
* dual_queue.allocation     -- peak extraction, suppression, matching and archived allocation rules.
* dual_queue.qualification  -- score subtraction, self-overlap qualification and the P1 contrast ladder.
* dual_queue.public_eval    -- public pixel control and review workloads (Supplement S6a).
* dual_queue.synthetic      -- synthetic periodic line-scan roll used by the demo and the tests.
"""

__version__ = "1.0.0"

from .registration import BlockRecord, RepeatBankIndex, register_group, signed_offsets  # noqa: F401
from .pixel_residual import TailCalibration, PixelResidualScorer  # noqa: F401
from .allocation import local_maxima, peak_table, merge_queues, fixed_cut_queue, exact_budget_queue  # noqa: F401
