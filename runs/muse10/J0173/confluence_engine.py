#!/usr/bin/env python3
"""Engine hợp nhất ba hệ (Manh Phái + Tử Vi + Human Design) — J0173.

Đọc Person + LifeEvent, gọi ba adapter, chuẩn hóa trọng số trên các hệ đủ
dữ kiện, áp thưởng đồng thuận / phạt mâu thuẫn, xuất ConfluenceResult hợp lệ
theo schema/event.schema.json.

Công thức điểm hội tụ (mọi tham số nằm trong weights.json, đều là giả định
thiết kế chưa hiệu chuẩn):

    raw    = Σ w_i · hướng_i · độ_mạnh_i        (hướng: ủng hộ +1, phản đối -1,
                                                  trung lập 0; w đã chuẩn hóa)
    thưởng = thuong_dong_thuan · dấu phía đa số · (đa_số - 1)/(số_hệ_đủ - 1)
             khi có ít nhất 2 hệ cùng hướng khác 0
    phạt   = -phat_mau_thuan · dấu(raw) · thiểu_số/(ủng_hộ + phản_đối)
             khi tồn tại cả hai hướng
    điểm   = kẹp(raw + thưởng + phạt, -1, 1)

Trọng số hiệu dụng = trọng số theo loại sự kiện × hệ số tin cậy giờ sinh,
rồi chuẩn hóa tổng = 1 trên các hệ không báo khong_du_du_kien.

CLI:
    python confluence_engine.py --persons persons.json \
        --events events.json --out results.json
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from adapters import ADAPTERS
from adapters.common import parse_date

BASE_DIR = Path(__file__).resolve().parent
HE_LIST = ["manh_phai", "tu_vi", "human_design"]
HUONG = {"ung_ho": 1.0, "phan_doi": -1.0, "trung_lap": 0.0}


# --------------------------------------------------------------------------
# Nạp dữ liệu và kiểm tra hợp lệ
# --------------------------------------------------------------------------

def load_json(path: str | Path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def load_weights(path: str | Path | None = None) -> dict:
    return load_json(path or BASE_DIR / "weights.json")


def load_schema(path: str | Path | None = None) -> dict:
    return load_json(path or BASE_DIR / "schema" / "event.schema.json")


def validate_instance(obj, def_name: str, schema: dict) -> None:
    """Kiểm một đối tượng theo $defs[def_name]; raise ValueError nếu sai."""
    try:
        import jsonschema
    except ImportError:
        _validate_fallback(obj, def_name)
        return
    subschema = {"$ref": f"#/$defs/{def_name}", "$defs": schema["$defs"]}
    validator = jsonschema.Draft202012Validator(
        subschema, format_checker=jsonschema.FormatChecker()
    )
    errors = sorted(validator.iter_errors(obj), key=lambda e: list(e.path))
    if errors:
        chi_tiet = "; ".join(
            f"{'.'.join(str(p) for p in e.path) or '(gốc)'}: {e.message}" for e in errors
        )
        raise ValueError(f"{def_name} không hợp lệ: {chi_tiet}")


def _validate_fallback(obj, def_name: str) -> None:
    """Bộ kiểm tối thiểu tự viết khi không cài được jsonschema."""
    required = {
        "Person": ["person_id", "gioi_tinh", "ngay_sinh", "gio_sinh", "mui_gio",
                   "vi_do", "kinh_do", "do_tin_cay_gio_sinh"],
        "LifeEvent": ["event_id", "person_id", "loai_su_kien", "thoi_gian_bat_dau",
                      "thoi_gian_ket_thuc", "do_phan_giai", "chieu_huong", "nguon", "ghi_chu"],
        "SystemSignal": ["he", "event_id", "du_doan", "do_manh", "cua_so_thoi_gian",
                         "luat_kich_hoat", "giai_thich"],
        "ConfluenceResult": ["event_id", "diem_hoi_tu", "muc_dong_thuan",
                             "tin_hieu_theo_he", "mau_thuan", "phien_ban_trong_so"],
    }[def_name]
    if not isinstance(obj, dict):
        raise ValueError(f"{def_name} không hợp lệ: phải là object")
    for field in required:
        if field not in obj:
            raise ValueError(f"{def_name} không hợp lệ: thiếu trường {field}")
    if def_name == "SystemSignal" and not (0 <= obj["do_manh"] <= 1):
        raise ValueError("SystemSignal không hợp lệ: do_manh ngoài 0..1")
    if def_name == "ConfluenceResult" and not (-1 <= obj["diem_hoi_tu"] <= 1):
        raise ValueError("ConfluenceResult không hợp lệ: diem_hoi_tu ngoài -1..1")


# --------------------------------------------------------------------------
# Trọng số
# --------------------------------------------------------------------------

def normalize_weights(base: dict, eligible: list[str]) -> dict:
    """Chuẩn hóa trọng số trên các hệ đủ dữ kiện; tổng = 1 (rỗng nếu không hệ nào đủ)."""
    tong = sum(max(base.get(he, 0.0), 0.0) for he in eligible)
    if not eligible or tong <= 0:
        return {}
    return {he: round(max(base.get(he, 0.0), 0.0) / tong, 6) for he in eligible}


def effective_weights(weights_cfg: dict, event_type: str, eligible: list[str],
                      person: dict | None = None) -> dict:
    """Trọng số theo loại sự kiện, nhân hệ số tin cậy giờ sinh, rồi chuẩn hóa."""
    bang = weights_cfg["trong_so_theo_loai_su_kien"]
    base = dict(bang.get(event_type) or bang["khac"])
    if person is not None:
        tin_cay = float(person.get("do_tin_cay_gio_sinh", 0.5))
        he_so_cfg = weights_cfg.get("he_so_tin_cay_gio_sinh", {})
        for he in base:
            cfg = he_so_cfg.get(he)
            if cfg:
                base[he] *= cfg["nen"] + cfg["he_so"] * tin_cay
    return normalize_weights(base, eligible)


# --------------------------------------------------------------------------
# Mâu thuẫn
# --------------------------------------------------------------------------

def _windows_overlap(a: dict, b: dict) -> bool | None:
    """True/False nếu so được hai cửa sổ; None nếu thiếu mốc thời gian."""
    try:
        a0, a1 = parse_date(a["bat_dau"]), parse_date(a["ket_thuc"])
        b0, b1 = parse_date(b["bat_dau"]), parse_date(b["ket_thuc"])
    except (TypeError, ValueError, KeyError):
        return None
    return a0 <= b1 and b0 <= a1


def detect_conflicts(signals: list[dict], weights_cfg: dict,
                     normalized: dict, person: dict | None = None) -> list[dict]:
    """Phân loại mâu thuẫn theo MAU_THUAN.md; không ép kết luận khi chưa phân xử được."""
    tham_so = weights_cfg.get("tham_so_hoi_tu", {})
    nguong_phan_xu = tham_so.get("nguong_phan_xu_do_manh", 0.35)
    conflicts: list[dict] = []

    for sig in signals:
        if sig["du_doan"] == "khong_du_du_kien":
            conflicts.append({
                "loai": "thieu_du_kien",
                "he_lien_quan": [sig["he"]],
                "mo_ta": f"Hệ {sig['he']} thiếu dữ kiện: {sig['giai_thich']}",
                "da_phan_xu": False,
                "quy_tac_phan_xu": "Loại hệ thiếu dữ kiện khỏi chuẩn hóa trọng số; không suy đoán thay.",
            })
        for mo_ta in sig.get("chi_tiet", {}).get("mau_thuan_noi_bo", []):
            conflicts.append({
                "loai": "trong_cung_he",
                "he_lien_quan": [sig["he"]],
                "mo_ta": mo_ta,
                "da_phan_xu": False,
                "quy_tac_phan_xu": "Giữ nguyên tín hiệu tổng của hệ và hạ mức đồng thuận; cần engine đầy đủ của hệ để phân xử.",
            })

    eligible = [s for s in signals if s["du_doan"] != "khong_du_du_kien"]
    pos = [s for s in eligible if s["du_doan"] == "ung_ho"]
    neg = [s for s in eligible if s["du_doan"] == "phan_doi"]
    if pos and neg:
        suc_pos = sum(normalized.get(s["he"], 0.0) * s["do_manh"] for s in pos)
        suc_neg = sum(normalized.get(s["he"], 0.0) * s["do_manh"] for s in neg)
        da_phan_xu = abs(suc_pos - suc_neg) >= nguong_phan_xu
        quy_tac = None
        if da_phan_xu:
            phia = "ủng hộ" if suc_pos > suc_neg else "phản đối"
            quy_tac = (
                f"Ưu tiên phía {phia} vì tổng trọng số×độ mạnh chênh "
                f"{abs(suc_pos - suc_neg):.3f} ≥ ngưỡng {nguong_phan_xu}."
            )
        elif person is not None and float(person.get("do_tin_cay_gio_sinh", 1.0)) < 0.4:
            quy_tac = (
                "Chưa phân xử được; độ tin cậy giờ sinh thấp nên trọng số Tử Vi/Manh Phái "
                "đã bị giảm qua hệ số tin cậy, nhưng chênh lệch sức tín hiệu chưa đủ ngưỡng."
            )
        conflicts.append({
            "loai": "huong",
            "he_lien_quan": [s["he"] for s in pos + neg],
            "mo_ta": (
                f"Hướng đối nghịch: ủng hộ bởi {[s['he'] for s in pos]}, "
                f"phản đối bởi {[s['he'] for s in neg]}; "
                f"sức ủng hộ {suc_pos:.3f}, sức phản đối {suc_neg:.3f}."
            ),
            "da_phan_xu": da_phan_xu,
            "quy_tac_phan_xu": quy_tac,
        })

    for i, a in enumerate(eligible):
        for b in eligible[i + 1:]:
            if _windows_overlap(a["cua_so_thoi_gian"], b["cua_so_thoi_gian"]) is False:
                conflicts.append({
                    "loai": "thoi_diem",
                    "he_lien_quan": [a["he"], b["he"]],
                    "mo_ta": (
                        f"Cửa sổ thời gian của {a['he']} "
                        f"({a['cua_so_thoi_gian']['bat_dau']}..{a['cua_so_thoi_gian']['ket_thuc']}) "
                        f"không giao cửa sổ của {b['he']} "
                        f"({b['cua_so_thoi_gian']['bat_dau']}..{b['cua_so_thoi_gian']['ket_thuc']})."
                    ),
                    "da_phan_xu": False,
                    "quy_tac_phan_xu": "Không ép hai tín hiệu lệch thời điểm thành một kết luận; hạ mức đồng thuận.",
                })
    return conflicts


# --------------------------------------------------------------------------
# Điểm hội tụ
# --------------------------------------------------------------------------

def compute_confluence(event: dict, signals: list[dict], weights_cfg: dict,
                       person: dict | None = None) -> dict:
    tham_so = weights_cfg.get("tham_so_hoi_tu", {})
    thuong_rate = tham_so.get("thuong_dong_thuan", 0.1)
    phat_rate = tham_so.get("phat_mau_thuan", 0.1)
    nguong_mau_thuan = tham_so.get("nguong_mau_thuan_huong", 0.25)

    eligible = [s for s in signals if s["du_doan"] != "khong_du_du_kien"]
    normalized = effective_weights(
        weights_cfg, event["loai_su_kien"], [s["he"] for s in eligible], person
    )
    conflicts = detect_conflicts(signals, weights_cfg, normalized, person)

    if not eligible:
        return {
            "event_id": event["event_id"],
            "diem_hoi_tu": 0.0,
            "muc_dong_thuan": "thap",
            "tin_hieu_theo_he": signals,
            "mau_thuan": conflicts,
            "phien_ban_trong_so": weights_cfg["phien_ban"],
            "trong_so_chuan_hoa": {},
        }

    raw = sum(
        normalized.get(s["he"], 0.0) * HUONG[s["du_doan"]] * s["do_manh"]
        for s in eligible
    )
    pos = sum(1 for s in eligible if s["du_doan"] == "ung_ho")
    neg = sum(1 for s in eligible if s["du_doan"] == "phan_doi")
    da_so, thieu_so = max(pos, neg), min(pos, neg)

    thuong = 0.0
    if da_so >= 2 and len(eligible) >= 2:
        dau_da_so = 1.0 if pos >= neg else -1.0
        thuong = thuong_rate * dau_da_so * (da_so - 1) / (len(eligible) - 1)
    phat = 0.0
    if pos and neg and raw != 0:
        phat = -phat_rate * math.copysign(1.0, raw) * thieu_so / (pos + neg)
    diem = max(-1.0, min(1.0, raw + thuong + phat))

    co_mau_thuan_huong_chua_phan_xu = any(
        c["loai"] == "huong" and not c["da_phan_xu"] for c in conflicts
    )
    co_mau_thuan_khac = any(
        c["loai"] in ("thoi_diem", "trong_cung_he") for c in conflicts
    )
    if pos and neg and co_mau_thuan_huong_chua_phan_xu and abs(raw) < nguong_mau_thuan:
        muc = "mau_thuan"
    elif da_so >= 2 and not (pos and neg) and abs(diem) >= 0.45 and not co_mau_thuan_khac:
        muc = "cao"
    elif da_so >= 2:
        muc = "trung_binh"
    elif pos and neg:
        muc = "trung_binh"  # 1-1 nhưng đã phân xử được bằng sức tín hiệu
    else:
        muc = "thap"

    return {
        "event_id": event["event_id"],
        "diem_hoi_tu": round(diem, 4),
        "muc_dong_thuan": muc,
        "tin_hieu_theo_he": signals,
        "mau_thuan": conflicts,
        "phien_ban_trong_so": weights_cfg["phien_ban"],
        "trong_so_chuan_hoa": normalized,
    }


def run(persons: list[dict], events: list[dict], weights_cfg: dict,
        schema: dict | None = None, adapters: dict | None = None) -> list[dict]:
    schema = schema or load_schema()
    adapters = adapters or ADAPTERS
    for person in persons:
        validate_instance(person, "Person", schema)
    by_id = {p["person_id"]: p for p in persons}
    results = []
    for event in events:
        validate_instance(event, "LifeEvent", schema)
        person = by_id.get(event["person_id"])
        if person is None:
            raise ValueError(
                f"Sự kiện {event['event_id']} gắn person_id không tồn tại: {event['person_id']}"
            )
        signals = [adapters[he](person, event) for he in HE_LIST]
        for sig in signals:
            validate_instance(sig, "SystemSignal", schema)
        result = compute_confluence(event, signals, weights_cfg, person)
        validate_instance(result, "ConfluenceResult", schema)
        results.append(result)
    return results


# --------------------------------------------------------------------------
# Hiệu chuẩn trọng số (cơ chế sẵn sàng, chưa chạy trên dữ liệu thật)
# --------------------------------------------------------------------------

def calibrate_weights_logistic(samples: list[dict], l2: float = 1.0,
                               learning_rate: float = 0.1, epochs: int = 500) -> dict:
    """Hồi quy logistic L2 tự viết để đề xuất trọng số từ dữ liệu có nhãn.

    samples: [{"features": {"manh_phai": x, "tu_vi": y, "human_design": z},
               "label": 0|1}, ...] với x = hướng × độ mạnh của hệ,
    label = 1 nếu sự kiện xảy ra đúng chiều hướng đã ghi.
    Trả trọng số softmax của hệ số hồi quy. Đây chỉ là cơ chế: kết quả chỉ
    được gọi là "đã hiệu chuẩn" khi chạy trên dữ liệu thật đủ lớn và ghi lại
    tập dữ liệu + phiên bản mới trong weights.json.
    """
    if not samples:
        raise ValueError("Không có mẫu hiệu chuẩn.")
    labels = {s["label"] for s in samples}
    if labels != {0, 1}:
        raise ValueError("Dữ liệu hiệu chuẩn phải có cả nhãn 0 và 1.")
    coef = {he: 0.0 for he in HE_LIST}
    bias = 0.0
    n = len(samples)
    for _ in range(epochs):
        grad = {he: 0.0 for he in HE_LIST}
        grad_bias = 0.0
        for s in samples:
            z = bias + sum(coef[he] * s["features"].get(he, 0.0) for he in HE_LIST)
            p = 1.0 / (1.0 + math.exp(-max(-35.0, min(35.0, z))))
            err = p - s["label"]
            for he in HE_LIST:
                grad[he] += err * s["features"].get(he, 0.0)
            grad_bias += err
        for he in HE_LIST:
            coef[he] -= learning_rate * (grad[he] / n + l2 * coef[he] / n)
        bias -= learning_rate * grad_bias / n
    exp_coef = {he: math.exp(coef[he]) for he in HE_LIST}
    tong = sum(exp_coef.values())
    return {
        "trong_so_de_xuat": {he: round(exp_coef[he] / tong, 6) for he in HE_LIST},
        "he_so_hoi_quy": {he: round(coef[he], 6) for he in HE_LIST},
        "bias": round(bias, 6),
        "so_mau": n,
        "ghi_chu": "Đề xuất từ hồi quy logistic L2; chưa phải trọng số chính thức cho tới khi được ghi vào weights.json kèm mô tả tập dữ liệu.",
    }


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _as_list(data, key: str) -> list:
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get(key), list):
        return data[key]
    raise ValueError(f"Dữ liệu đầu vào phải là danh sách hoặc object có khóa '{key}'.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Engine điểm hội tụ đa hệ J0173")
    parser.add_argument("--persons", required=True, help="File JSON danh sách Person")
    parser.add_argument("--events", required=True, help="File JSON danh sách LifeEvent")
    parser.add_argument("--out", required=True, help="File JSON kết quả")
    parser.add_argument("--weights", default=None, help="File weights.json (mặc định cạnh script)")
    parser.add_argument("--schema", default=None, help="File event.schema.json (mặc định cạnh script)")
    args = parser.parse_args(argv)

    persons = _as_list(load_json(args.persons), "persons")
    events = _as_list(load_json(args.events), "events")
    weights_cfg = load_weights(args.weights)
    schema = load_schema(args.schema)
    try:
        results = run(persons, events, weights_cfg, schema)
    except ValueError as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        return 2
    output = {"phien_ban_trong_so": weights_cfg["phien_ban"], "results": results}
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(output, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print(f"Đã chấm {len(results)} sự kiện -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
