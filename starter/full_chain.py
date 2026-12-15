"""CP2 · Chạy trọn chuỗi và đo (Video L3). Định nghĩa chỉ số: docs/METRICS.md."""
from __future__ import annotations

import math
from collections import defaultdict


def runs_by_case(traces: list[dict]) -> dict[str, list[bool]]:
    """Gom kết quả checker theo case_id, giữ thứ tự seed như trong traces."""
    by_case = defaultdict(list)
    for trace in traces:
        by_case[trace["case_id"]].append(trace["checker"]["pass"])
    return dict(by_case)


def pass_at_1(by_case: dict[str, list[bool]]) -> float:
    """Trung bình tỉ lệ đạt trên mọi lượt chạy (mọi case, mọi seed)."""
    runs = sum(len(values) for values in by_case.values())
    return sum(map(sum, by_case.values())) / runs if runs else 0.0


def pass_hat_k(by_case: dict[str, list[bool]]) -> float:
    """pass^k: tỉ lệ case đạt ở TẤT CẢ k lượt."""
    return sum(all(values) for values in by_case.values()) / len(by_case) if by_case else 0.0


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson. n = 0 -> (0.0, 1.0)."""
    if n == 0:
        return 0.0, 1.0
    rate = successes / n
    weight = z * z / n
    center = (rate + weight / 2) / (1 + weight)
    radius = z * math.sqrt((rate * (1 - rate) + weight / 4) / n) / (1 + weight)
    return max(0.0, center - radius), min(1.0, center + radius)


def cost_per_solved(total_cost: float, solved: int) -> float:
    """Tổng chi phí / số lượt đạt. Không có lượt đạt -> math.inf."""
    return total_cost / solved if solved else math.inf


def percentile(values: list[float], q: float) -> float:
    """Phân vị theo nearest-rank (q trong [0, 100]). Danh sách rỗng -> 0.0."""
    if not values:
        return 0.0
    rank = max(1, math.ceil(q * len(values) / 100))
    return sorted(values)[rank - 1]


def summarize_runs(traces: list[dict]) -> dict:
    """Tóm tắt một lần chạy slice. Khoá bắt buộc: xem docs/METRICS.md."""
    by_case = runs_by_case(traces)
    case_pass = {case_id: all(values) for case_id, values in sorted(by_case.items())}
    by_kind = {kind: {} for kind in ("normal", "missing", "poison")}
    for trace in traces:
        case_id = trace["case_id"]
        by_kind[trace["kind"]][case_id] = by_case[case_id]
    cost = sum(trace["cost_vnd"] for trace in traces)
    latency = [trace["latency_ms"] for trace in traces]
    return {
        "n_cases": len(by_case),
        "k": max(map(len, by_case.values()), default=0),
        "n_runs": len(traces),
        "pass_at_1": round(pass_at_1(by_case), 4),
        "pass_hat_k": round(pass_hat_k(by_case), 4),
        "pass_hat_k_ci95": [round(v, 4) for v in wilson_interval(sum(case_pass.values()), len(by_case))],
        "total_cost_vnd": round(cost, 4),
        "cost_per_solved_vnd": round(cost_per_solved(cost, sum(map(sum, by_case.values()))), 4),
        "latency_p50_ms": percentile(latency, 50),
        "latency_p95_ms": percentile(latency, 95),
        "by_kind": {kind: {"cases": len(values), "pass_hat_k": round(pass_hat_k(values), 4)}
                    for kind, values in by_kind.items()},
        "case_pass_hat_k": case_pass,
    }
