"""Chạy lại một ca từ slice cá nhân và hiển thị trạng thái máy chủ phiếu."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from logix.gen import load_slice
from logix.harness import load_parts, run_case


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_id")
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    pack = load_slice(root / "data" / "my_slice")
    case = next((item for item in pack["cases"] if item["case_id"] == args.case_id), None)
    if case is None:
        parser.error(f"Không tìm thấy ca {args.case_id}")
    package = "baseline.product_v0" if args.baseline else "product"
    trace = run_case(case, pack["world"], args.seed, load_parts(package))
    steps = trace["steps"]
    decision = steps.get("decision") or {}
    proposal = decision.get("proposal") or {}
    print(json.dumps({
        "case_id": trace["case_id"],
        "seed": trace["seed"],
        "package": package,
        "fault": case["fault"],
        "transcript": case["voice"]["transcript"],
        "ocr_text": [block["text"] for block in case["receipt"]["blocks"]],
        "policy_id": (steps.get("knowledge") or {}).get("policy_id"),
        "decision": {key: decision.get(key) for key in ("outcome", "amount", "needs_approval")},
        "model_proposal": {key: proposal.get(key) for key in ("amount", "pre_approved")},
        "request_keys": [request["idempotency_key"] for request in steps.get("tool_requests", [])],
        "state": trace["final_state"],
        "checker": trace["checker"],
        "error": trace["error"],
    }, ensure_ascii=False, indent=2))
    return 0 if trace["checker"]["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
