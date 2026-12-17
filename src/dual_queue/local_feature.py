"""Local feature control LF (Supplement S1b).

The grayscale block is replicated to three channels and, at threefold input scale with ImageNet
normalization, layers 2 and 3 of a frozen ImageNet Wide-ResNet-50-2 are average-pooled over 3 x 3 windows
with stride 1; layer 3 is resized to layer 2, and the concatenation is projected to 256 dimensions by a fixed
Gaussian random matrix, giving phi(X)(t). The score is

    Lambda_i(t) = min_{j in N_i} min_{delta in {-1,0,1}^2} || phi(X_i)(t) - phi(X_j)(clip(t + delta)) ||_2

and Lambda_i is resized bilinearly (align_corners=False) to native pixels. The bank N_i is the same six
repeats used by D, so the reference shares the sensor columns and the acquisition pass with the block.

'WideResNetEncoder' is the encoder of the manuscript (torchvision weights IMAGENET1K_V1).
'LightweightEncoder' is a fixed, seeded random convolutional stack with the same pooling, resizing and
projection; it exists only so that the synthetic demo and the tests run in seconds on a CPU.
"""
from __future__ import annotations

from typing import Optional, Sequence, Tuple

import numpy as np
import torch
import torch.nn.functional as F

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def random_projection(out_dim: int, in_dim: int, seed: int = 0) -> torch.Tensor:
    """Fixed Gaussian random projection with entries N(0, 1/out_dim)."""
    g = torch.Generator().manual_seed(int(seed))
    return torch.randn(out_dim, in_dim, generator=g) / float(np.sqrt(out_dim))


def _pool_concat_project(l2: torch.Tensor, l3: torch.Tensor, R: torch.Tensor) -> torch.Tensor:
    p2 = F.avg_pool2d(l2, 3, 1, 1)
    p3 = F.interpolate(F.avg_pool2d(l3, 3, 1, 1), size=l2.shape[-2:], mode="bilinear", align_corners=False)
    return F.conv2d(torch.cat([p2, p3], 1), R[:, :, None, None].to(l2.dtype))


class WideResNetEncoder(torch.nn.Module):
    """phi(X) of Supplement S1b: frozen Wide-ResNet-50-2 layers 2-3 at threefold input scale, 256-D projection."""

    def __init__(self, input_scale: float = 3.0, proj_dim: int = 256, seed: int = 0, device: str = "cpu",
                 pretrained: bool = True):
        super().__init__()
        import torchvision
        weights = torchvision.models.Wide_ResNet50_2_Weights.IMAGENET1K_V1 if pretrained else None
        net = torchvision.models.wide_resnet50_2(weights=weights).eval()
        for p in net.parameters():
            p.requires_grad_(False)
        self.net = net.to(device)
        self.input_scale = float(input_scale)
        self.device = device
        self.register_buffer("R", random_projection(proj_dim, 512 + 1024, seed).to(device))
        self.register_buffer("mean", torch.tensor(IMAGENET_MEAN, device=device).view(1, 3, 1, 1))
        self.register_buffer("std", torch.tensor(IMAGENET_STD, device=device).view(1, 3, 1, 1))

    @torch.no_grad()
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """x: (B, H, W) gray levels in [0, 255]. Returns (B, proj_dim, h, w)."""
        x = (x.to(self.device).float() / 255.0).clamp(0, 1)[:, None]
        if self.input_scale != 1.0:
            x = F.interpolate(x, scale_factor=self.input_scale, mode="bicubic", align_corners=False).clamp(0, 1)
        x = (x.expand(-1, 3, -1, -1) - self.mean) / self.std
        n = self.net
        x = n.maxpool(n.relu(n.bn1(n.conv1(x))))
        l2 = n.layer2(n.layer1(x))
        l3 = n.layer3(l2)
        return _pool_concat_project(l2, l3, self.R)


class LightweightEncoder(torch.nn.Module):
    """Fast stand-in for the demo and tests: seeded random convolutions, same pooling and projection."""

    def __init__(self, proj_dim: int = 64, seed: int = 0, width: Tuple[int, int] = (32, 64)):
        super().__init__()
        g = torch.Generator().manual_seed(int(seed))
        c1, c2 = width
        self.w1 = torch.nn.Parameter(torch.randn(c1, 1, 5, 5, generator=g) / 5.0, requires_grad=False)
        self.w2 = torch.nn.Parameter(torch.randn(c1, c1, 3, 3, generator=g) / float(np.sqrt(9 * c1)),
                                     requires_grad=False)
        self.w3 = torch.nn.Parameter(torch.randn(c2, c1, 3, 3, generator=g) / float(np.sqrt(9 * c1)),
                                     requires_grad=False)
        self.register_buffer("R", random_projection(proj_dim, c1 + c2, seed + 1))

    @torch.no_grad()
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = (x.float() / 255.0 - 0.5)[:, None]
        l1 = F.relu(F.conv2d(x, self.w1, stride=2, padding=2))
        l2 = F.relu(F.conv2d(l1, self.w2, stride=2, padding=1))
        l3 = F.relu(F.conv2d(l2, self.w3, stride=2, padding=1))
        return _pool_concat_project(l2, l3, self.R)


@torch.no_grad()
def local_feature_scores(encoder: torch.nn.Module, blocks: np.ndarray, banks: np.ndarray, shift: int = 1,
                         batch_size: int = 16, out_shape: Optional[Tuple[int, int]] = None) -> np.ndarray:
    """Compute the LF score of Supplement S1b for a batch of blocks.

    blocks: (B, H, W) registered blocks X_i; banks: (B, 6, H, W) their repeats X_j, j in N_i.
    Returns Lambda_i resized bilinearly (align_corners=False) to native pixels, shape (B, H, W).
    The +-1-token search uses replicate padding, which is the clip() of Supplement S1b.
    """
    blocks = np.asarray(blocks, np.float32)
    banks = np.asarray(banks, np.float32)
    B, H, W = blocks.shape
    n_rep = banks.shape[1]
    out_shape = out_shape or (H, W)
    out = np.empty((B,) + tuple(out_shape), np.float32)
    s = int(shift)
    for b0 in range(0, B, batch_size):
        b1 = min(B, b0 + batch_size)
        nb = b1 - b0
        x = torch.from_numpy(np.concatenate([blocks[b0:b1], banks[b0:b1].reshape(-1, H, W)], 0))
        f = encoder(x).float().cpu()
        ft = f[:nb]
        C, h, w = ft.shape[1:]
        fd = f[nb:].view(nb, n_rep, C, h, w)
        fdp = F.pad(fd.flatten(0, 1), (s, s, s, s), mode="replicate").view(nb, n_rep, C, h + 2 * s, w + 2 * s)
        best = torch.full((nb, h, w), float("inf"))
        for dy in range(2 * s + 1):
            for dx in range(2 * s + 1):
                ref = fdp[:, :, :, dy:dy + h, dx:dx + w]
                dist = (ref - ft[:, None]).square().sum(2).min(1).values
                best = torch.minimum(best, dist)
        lam = best.clamp_min(0).sqrt()[:, None]
        out[b0:b1] = F.interpolate(lam, size=out_shape, mode="bilinear", align_corners=False)[:, 0].numpy()
    return out
