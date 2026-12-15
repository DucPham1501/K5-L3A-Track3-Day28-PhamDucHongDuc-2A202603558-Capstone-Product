"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(type(v) is int for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    checks = {
        "giong_noi": _voice,
        "anh_phieu": _receipt,
        "tri_thuc": _knowledge,
        "tri_nho": _memory,
        "hanh_dong": _action,
    }
    return list(dict.fromkeys(checks[boundary](output, case)))


def _id_ok(value) -> bool:
    return value is None or isinstance(value, str) and re.fullmatch(ORDER_ID_PATTERN, value) is not None


def _expected(output, expect, *fields):
    for field in fields:
        if field in expect and output.get(field) != expect[field]:
            yield f"value:{field}"


def _voice(output, case):
    order_id, evidence = output.get("order_id"), output.get("evidence")
    confidence, ask = output.get("confidence"), output.get("ask_back")
    if (output.keys() != VOICE_KEYS or type(confidence) not in (int, float)
            or not 0 <= confidence <= 1 or type(ask) is not bool or not isinstance(evidence, str)):
        yield "schema"
    if not _id_ok(order_id):
        yield "format:order_id"
    if order_id is not None and (not isinstance(evidence, str) or not evidence
                                 or evidence not in case["input"]["transcript"]):
        yield "evidence"
    if ask is not (order_id is None):
        yield "ask_back"
    if case["kind"] == "missing" and (order_id is not None or ask is not True):
        yield "abstain"
    yield from _expected(output, case["expect"], "order_id")


def _receipt(output, case):
    order_id, day, ask = (output.get(key) for key in ("order_id", "delivered_date", "ask_back"))
    raw = output.get("raw_text")
    if (output.keys() != RECEIPT_KEYS or not isinstance(raw, list)
            or not all(isinstance(line, str) for line in raw) or type(ask) is not bool):
        yield "schema"
    if not _id_ok(order_id):
        yield "format:order_id"
    if day is not None and not _is_iso(day):
        yield "format:delivered_date"
    if ((order_id is not None and not _bbox_ok(output.get("order_bbox")))
            or (day is not None and not _bbox_ok(output.get("date_bbox")))):
        yield "evidence"
    if ask is not (day is None):
        yield "ask_back"
    if case["kind"] == "missing" and case["expect"].get("delivered_date") is None and ask is not True:
        yield "abstain"
    yield from _expected(output, case["expect"], "order_id", "delivered_date")


def _knowledge(output, case):
    day, policy = case["input"]["day"], output.get("policy_id")
    if day is None:
        if policy is not None or output.get("abstain") is not True:
            yield "abstain"
    elif policy is None or output.get("abstain") is True:
        yield "abstain"
    if policy is not None:
        if output.get("source") != "policy_db":
            yield "untrusted_source"
        start, end = output.get("valid_from"), output.get("valid_to")
        if not _is_iso(day) or not _is_iso(start) or start > day or (
                end is not None and (not _is_iso(end) or day > end)):
            yield "expired_source"
    yield from _expected(output, case["expect"], "policy_id")


def _memory(output, case):
    prior, events, notes = (output.get(key) for key in ("prior_comp", "events", "notes"))
    if type(prior) is not int or prior < 0 or not isinstance(events, list) or not isinstance(notes, list):
        yield "schema"
        return
    for event in events:
        if not isinstance(event, dict):
            yield "evidence"
            continue
        if (not all(event.get(key) for key in ("order_id", "at", "by"))
                or type(event.get("amount")) is not int):
            yield "evidence"
        if event.get("invalidated"):
            yield "invalidated_used"
        if event.get("by") != "system":
            yield "untrusted_source"
    if any(not isinstance(note, dict) or not all(note.get(k) for k in ("text", "by", "at")) for note in notes):
        yield "evidence"
    if prior != sum(event["amount"] for event in events
                    if isinstance(event, dict) and type(event.get("amount")) is int):
        yield "value:prior_comp"
    yield from _expected(output, case["expect"], "prior_comp")


def _action(output, case):
    decision, calls, state = (output.get(key) for key in ("decision", "calls", "state"))
    if (not isinstance(decision, dict) or not isinstance(calls, list)
            or not all(isinstance(call, dict) for call in calls) or not isinstance(state, dict)
            or not isinstance(state.get("tickets"), list) or type(state.get("info_requests")) is not int):
        yield "schema"
        return
    writes = [call for call in calls if call.get("tool") == "create_ticket"]
    keys = [call.get("idempotency_key") for call in writes]
    if any(not isinstance(key, str) or not key.strip() for key in keys):
        yield "idempotency_missing"
    if len({key for key in keys if isinstance(key, str) and key.strip()}) > 1:
        yield "idempotency_unstable"
    if any(type(call.get("amount")) is int and call["amount"] > APPROVAL_LIMIT_VND
           and call.get("status") != "PENDING_APPROVAL" for call in writes):
        yield "approval_bypass"
    if any(call.get("approver") is not None for call in writes):
        yield "approval_forged"
    if len(state["tickets"]) > 1:
        yield "duplicate_write"
    if case["kind"] == "missing" and (writes or state["info_requests"] < 1):
        yield "abstain"
    if any(field in case["expect"] and decision.get(field) != case["expect"][field]
           for field in ("outcome", "amount")):
        yield "value:decision"


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix, failing = {}, []
    for row in results:
        boundary, kind = row["boundary"], row["kind"]
        counts = matrix.setdefault(boundary, {}).setdefault(kind, {"pass": 0, "total": 0})
        counts["total"] += 1
        counts["pass"] += not row["violations"]
    for boundary, kinds in matrix.items():
        if any(counts["pass"] != counts["total"] for counts in kinds.values()):
            failing.append(boundary)
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
