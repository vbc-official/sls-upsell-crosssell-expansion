#!/usr/bin/env python3
"""Python runner and input validator for sls-upsell-crosssell-expansion."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "190",
  "slug": "sls-upsell-crosssell-expansion",
  "title": "Kịch bản bán thêm (Upsell) và bán chéo (Cross-sell) khách hàng cũ",
  "description": "Xây dựng chiến lược và kịch bản bán thêm (nâng cấp gói/số lượng) và bán chéo (sản phẩm/dịch vụ bổ trợ) cho tập khách hàng hiện hữu dựa trên dấu hiệu sử dụng thực tế, giúp tăng giá trị vòng đời khách hàng (LTV) với chi phí thấp.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Ma trận sản phẩm (Product Matrix)",
      "detail": "Các gói nâng cấp (Upsell path) và các sản phẩm/phụ kiện đi kèm hợp lý (Cross-sell bundles)."
    },
    {
      "field": "Dữ liệu hành vi & Mức sử dụng",
      "detail": "Khách hàng đạt >= 80% hạn mức gói hiện tại, tần suất mua lặp lại cao, hoặc điểm CSAT/NPS cao."
    },
    {
      "field": "Lịch sử mua hàng & Sự cố",
      "detail": "Kiểm tra khách có đang gặp khiếu nại chưa giải quyết xong không (cấm bán thêm khi khách đang bức xúc)."
    },
    {
      "field": "Ưu đãi dành riêng cho khách cũ",
      "detail": "Chính sách giá tri ân, miễn phí chuyển đổi hoặc dùng thử tính năng cao cấp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xây dựng Ma trận sản phẩm tiếp nối (Next-Best-Offer Matrix)",
      "actions": [
        "Lập bảng ánh xạ: Khách đang dùng Sản phẩm A có xu hướng cần Sản phẩm B (Cross-sell) hoặc Gói A+ (Upsell) vào thời điểm nào.",
        "Định lượng lợi ích cộng thêm (ví dụ: mua kèm giúp tiết kiệm 15% hoặc tự động hóa thêm bước X)."
      ]
    },
    {
      "stepTitle": "Thiết lập bộ Dấu hiệu kích hoạt (Expansion Triggers)",
      "actions": [
        "Xác định các sự kiện vàng để mở lời: Khách đạt 80-90% dung lượng/hạn mức, khách mở thêm chi nhánh, khách vừa chấm điểm NPS 9-10, hoặc vừa hoàn thành Onboarding thành công.",
        "Thiết lập cảnh báo tự động trên CRM báo cho AM/CSKH khi khách hàng chạm các dấu hiệu này."
      ]
    },
    {
      "stepTitle": "Soạn kịch bản tiếp cận tư vấn tự nhiên (Value-first Pitch)",
      "actions": [
        "Mở đầu bằng việc ghi nhận kết quả tốt của khách hàng hiện tại thay vì vào thẳng việc chào mua.",
        "Chỉ ra giới hạn hoặc cơ hội bị bỏ lỡ nếu giữ nguyên gói cũ, sau đó đề xuất dùng thử (Free Trial) hoặc gói nâng cấp như một giải pháp hỗ trợ tăng trưởng."
      ]
    },
    {
      "stepTitle": "Triển khai chiến dịch Bundle và Ưu đãi thành viên",
      "actions": [
        "Thiết kế gói Combo/Addon dành riêng cho khách hàng hiện hữu với quy trình ký phụ lục hợp đồng hoặc thanh toán 1 chạm đơn giản.",
        "Phối hợp gửi thông báo qua Email/Zalo ZNS cá nhân hóa đúng sản phẩm khách hàng đang thiếu."
      ]
    },
    {
      "stepTitle": "Đo lường tỷ lệ chuyển đổi và phản hồi khách hàng",
      "actions": [
        "Theo dõi Tỷ lệ mở rộng (Expansion Rate), Giá trị đơn hàng trung bình (AOV) và Tỷ lệ hủy gói sau khi nâng cấp.",
        "Đảm bảo tỷ lệ hài lòng CSAT không bị sụt giảm khi đẩy mạnh hoạt động bán thêm."
      ]
    }
  ],
  "rules": [
    "Quy tắc Chốt chặn an toàn: TUYỆT ĐỐI KHÔNG chào bán Upsell/Cross-sell khi khách hàng đang có ticket khiếu nại mở hoặc điểm CSAT gần nhất < 4/5.",
    "Chi phí bán thêm: Chi phí bán cho khách hàng cũ thường chỉ bằng 1/5 đến 1/3 chi phí tìm khách hàng mới (CAC), tỷ lệ thành công đạt 60-70% nếu đúng thời điểm.",
    "Tỷ lệ Expansion MRR mục tiêu: Đạt tối thiểu 20-30% tổng doanh thu mới hàng tháng đối với mô hình định kỳ."
  ],
  "pitfalls": [
    "Nhân viên vừa thấy khách có sự cố gọi lên tổng đài liền tranh thủ chào bán gói mới, gây phản cảm cực độ.",
    "Ép bán sản phẩm không thực sự cần thiết với quy mô hiện tại của khách, dẫn đến khách hủy toàn bộ hợp đồng sau vài tháng.",
    "Chính sách hoa hồng không thưởng cho Upsell/Cross-sell khiến đội ngũ phụ trách khách cũ không có động lực tư vấn mở rộng."
  ],
  "checklist": [
    "Ma trận Next-Best-Offer (ánh xạ sản phẩm hiện tại sang cơ hội Upsell/Cross-sell).",
    "Danh sách 5+ Dấu hiệu kích hoạt (Triggers) tích hợp cảnh báo trên CRM.",
    "Bộ kịch bản mở lời bán thêm/bán chéo qua Điện thoại, Zalo và Email.",
    "Quy trình xử lý nâng cấp/ký phụ lục nhanh gọn và bảng theo dõi Expansion Revenue."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
