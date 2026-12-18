#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
