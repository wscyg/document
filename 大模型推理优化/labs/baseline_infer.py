#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最小可运行的推理基线：
- 若可用，使用 PyTorch 在 CPU/GPU 上跑一个小型伪解码器；否则退化为 NumPy 模拟。
- 记录 tokens/s、p50/p95 单 token 解码延迟，并输出到 benchmarks/baseline.json。
"""

import json
import math
import os
import random
import statistics
import sys
import time
from dataclasses import dataclass
from typing import List, Optional, Tuple

try:
    import torch  # type: ignore
    TORCH_AVAILABLE = True
except Exception:
    TORCH_AVAILABLE = False

import platform


@dataclass
class BaselineConfig:
    vocab_size: int = 32000
    hidden_size: int = 512
    context_length: int = 64
    max_new_tokens: int = 64
    batch_size: int = 1
    device: str = "auto"  # "auto" | "cpu" | "cuda"
    seed: int = 42


def _time_ms() -> float:
    return time.perf_counter() * 1000.0


def _percentile(values: List[float], q: float) -> float:
    if not values:
        return 0.0
    values_sorted = sorted(values)
    k = (len(values_sorted) - 1) * (q / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return values_sorted[int(k)]
    d0 = values_sorted[f] * (c - k)
    d1 = values_sorted[c] * (k - f)
    return d0 + d1


def _write_json(path: str, obj: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def _env_info() -> dict:
    info = {
        "python": sys.version.split(" ")[0],
        "platform": platform.platform(),
        "torch_available": TORCH_AVAILABLE,
    }
    if TORCH_AVAILABLE:
        info["torch_version"] = getattr(torch, "__version__", "?")
        info["cuda_available"] = torch.cuda.is_available()
        if torch.cuda.is_available():
            try:
                info["cuda_device"] = torch.cuda.get_device_name(0)
                info["cuda_capability"] = torch.cuda.get_device_capability(0)
            except Exception:
                pass
    return info


def run_numpy(cfg: BaselineConfig) -> Tuple[dict, List[float]]:
    import numpy as np
    rng = np.random.default_rng(cfg.seed)
    # 模拟：embedding -> 简单 MLP -> logits（不做注意力以保持普适性）
    E = rng.standard_normal((cfg.vocab_size, cfg.hidden_size), dtype=np.float32)
    W1 = rng.standard_normal((cfg.hidden_size, cfg.hidden_size), dtype=np.float32)
    W2 = rng.standard_normal((cfg.hidden_size, cfg.vocab_size), dtype=np.float32)

    # 预填充 context
    ctx_tokens = rng.integers(0, cfg.vocab_size, size=(cfg.batch_size, cfg.context_length), dtype=np.int32)
    _ = E[ctx_tokens]  # 模拟查表

    latencies_ms: List[float] = []
    start_all = _time_ms()
    for _step in range(cfg.max_new_tokens):
        t0 = _time_ms()
        last_token_ids = rng.integers(0, cfg.vocab_size, size=(cfg.batch_size,), dtype=np.int32)
        x = E[last_token_ids]  # [B, H]
        h = x @ W1  # [B, H]
        h = np.tanh(h)
        logits = h @ W2  # [B, V]
        # 采样（greedy）
        _ = logits.argmax(axis=-1)
        latencies_ms.append(_time_ms() - t0)
    total_ms = _time_ms() - start_all

    metrics = {
        "tokens": cfg.max_new_tokens * cfg.batch_size,
        "time_ms": total_ms,
        "tokens_per_s": (cfg.max_new_tokens * cfg.batch_size) / (total_ms / 1000.0 + 1e-9),
    }
    return metrics, latencies_ms


def run_torch(cfg: BaselineConfig) -> Tuple[dict, List[float]]:
    assert TORCH_AVAILABLE
    random.seed(cfg.seed)
    torch.manual_seed(cfg.seed)

    device = cfg.device
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"

    E = torch.randn(cfg.vocab_size, cfg.hidden_size, device=device, dtype=torch.float32)
    W1 = torch.randn(cfg.hidden_size, cfg.hidden_size, device=device, dtype=torch.float32)
    W2 = torch.randn(cfg.hidden_size, cfg.vocab_size, device=device, dtype=torch.float32)

    ctx_tokens = torch.randint(cfg.vocab_size, (cfg.batch_size, cfg.context_length), device=device)
    _ = E.index_select(0, ctx_tokens.view(-1)).view(cfg.batch_size, cfg.context_length, cfg.hidden_size)
    latencies_ms: List[float] = []
    torch.cuda.synchronize() if device == "cuda" else None
    start_all = _time_ms()
    for _step in range(cfg.max_new_tokens):
        t0 = _time_ms()
        last_token_ids = torch.randint(cfg.vocab_size, (cfg.batch_size,), device=device)
        x = E.index_select(0, last_token_ids)  # [B, H]
        h = torch.tanh(x @ W1)
        logits = h @ W2
        _ = torch.argmax(logits, dim=-1)
        torch.cuda.synchronize() if device == "cuda" else None
        latencies_ms.append(_time_ms() - t0)
    torch.cuda.synchronize() if device == "cuda" else None
    total_ms = _time_ms() - start_all

    metrics = {
        "tokens": cfg.max_new_tokens * cfg.batch_size,
        "time_ms": total_ms,
        "tokens_per_s": (cfg.max_new_tokens * cfg.batch_size) / (total_ms / 1000.0 + 1e-9),
        "device": device,
    }
    return metrics, latencies_ms


def main(argv: Optional[List[str]] = None) -> int:
    import argparse

    p = argparse.ArgumentParser(description="最小推理基线（Torch/NumPy 自适应）")
    p.add_argument("--vocab-size", type=int, default=32000)
    p.add_argument("--hidden-size", type=int, default=512)
    p.add_argument("--context-length", type=int, default=64)
    p.add_argument("--max-new-tokens", type=int, default=64)
    p.add_argument("--batch-size", type=int, default=1)
    p.add_argument("--device", type=str, default="auto", choices=["auto", "cpu", "cuda"])
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--out", type=str, default="benchmarks/baseline.json")
    args = p.parse_args(argv)

    cfg = BaselineConfig(
        vocab_size=args.vocab_size,
        hidden_size=args.hidden_size,
        context_length=args.context_length,
        max_new_tokens=args.max_new_tokens,
        batch_size=args.batch_size,
        device=args.device,
        seed=args.seed,
    )

    try:
        if TORCH_AVAILABLE:
            metrics, lats = run_torch(cfg)
            backend = "torch"
        else:
            metrics, lats = run_numpy(cfg)
            backend = "numpy"
        p50 = _percentile(lats, 50.0)
        p95 = _percentile(lats, 95.0)
        result = {
            "backend": backend,
            "env": _env_info(),
            "config": cfg.__dict__,
            "metrics": {
                **metrics,
                "latency_ms_p50": p50,
                "latency_ms_p95": p95,
            },
        }
        _write_json(args.out, result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as e:
        print(f"[baseline_infer] 失败: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

