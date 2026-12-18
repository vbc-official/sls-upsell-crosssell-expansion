---
name: sls-upsell-crosssell-expansion
description: >-
  Kích hoạt khi: Chi phí tìm kiếm khách hàng mới (CAC) ngày càng đắt đỏ nhưng doanh thu từ khách hàng cũ đang bị bỏ ngỏ. Xây dựng chiến lược và kịch bản bán thêm (nâng cấp gói/số lượng) và bán chéo (sản phẩm/dịch vụ bổ trợ) cho tập khách hàng hiện hữu dựa trên dấu hiệu sử dụng thực tế, giúp tăng giá trị vòng đời khách hàng (LTV) với chi phí thấp. Đầu ra: Ma trận Next-Best-Offer (ánh xạ sản phẩm hiện tại sang cơ hội Upsell/Cross-sell).
---

# Kịch bản bán thêm (Upsell) và bán chéo (Cross-sell) khách hàng cũ

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Repository:** `vbc-official/sls-upsell-crosssell-expansion`

## 1. Khi nào kích hoạt
- Chi phí tìm kiếm khách hàng mới (CAC) ngày càng đắt đỏ nhưng doanh thu từ khách hàng cũ đang bị bỏ ngỏ.
- Đội CSKH hoặc Account Manager ngại chào bán thêm vì sợ làm phiền khách hàng hoặc không biết thời điểm nào mở lời tự nhiên nhất.
- Doanh nghiệp có nhiều dòng sản phẩm/gói dịch vụ nhưng khách hàng thường chỉ mua 1 sản phẩm đơn lẻ.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Khái niệm Expansion Revenue (Upsell & Cross-sell) và chỉ số LTV/CAC trong tăng trưởng bền vững.
- Quy tắc 'Trigger-based Expansion': Chỉ đề xuất nâng cấp hoặc bán thêm khi khách hàng đã đạt được giá trị ban đầu (First Value) hoặc chạm ngưỡng giới hạn gói.
- Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 (cấm ép buộc mua kèm sản phẩm dịch vụ trái ý muốn, đảm bảo minh bạch điều khoản nâng cấp).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Ma trận sản phẩm (Product Matrix)** | Các gói nâng cấp (Upsell path) và các sản phẩm/phụ kiện đi kèm hợp lý (Cross-sell bundles). |
| **Dữ liệu hành vi & Mức sử dụng** | Khách hàng đạt >= 80% hạn mức gói hiện tại, tần suất mua lặp lại cao, hoặc điểm CSAT/NPS cao. |
| **Lịch sử mua hàng & Sự cố** | Kiểm tra khách có đang gặp khiếu nại chưa giải quyết xong không (cấm bán thêm khi khách đang bức xúc). |
| **Ưu đãi dành riêng cho khách cũ** | Chính sách giá tri ân, miễn phí chuyển đổi hoặc dùng thử tính năng cao cấp. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xây dựng Ma trận sản phẩm tiếp nối (Next-Best-Offer Matrix)
  - Lập bảng ánh xạ: Khách đang dùng Sản phẩm A có xu hướng cần Sản phẩm B (Cross-sell) hoặc Gói A+ (Upsell) vào thời điểm nào.
  - Định lượng lợi ích cộng thêm (ví dụ: mua kèm giúp tiết kiệm 15% hoặc tự động hóa thêm bước X).

### Bước 2: Thiết lập bộ Dấu hiệu kích hoạt (Expansion Triggers)
  - Xác định các sự kiện vàng để mở lời: Khách đạt 80-90% dung lượng/hạn mức, khách mở thêm chi nhánh, khách vừa chấm điểm NPS 9-10, hoặc vừa hoàn thành Onboarding thành công.
  - Thiết lập cảnh báo tự động trên CRM báo cho AM/CSKH khi khách hàng chạm các dấu hiệu này.

### Bước 3: Soạn kịch bản tiếp cận tư vấn tự nhiên (Value-first Pitch)
  - Mở đầu bằng việc ghi nhận kết quả tốt của khách hàng hiện tại thay vì vào thẳng việc chào mua.
  - Chỉ ra giới hạn hoặc cơ hội bị bỏ lỡ nếu giữ nguyên gói cũ, sau đó đề xuất dùng thử (Free Trial) hoặc gói nâng cấp như một giải pháp hỗ trợ tăng trưởng.

### Bước 4: Triển khai chiến dịch Bundle và Ưu đãi thành viên
  - Thiết kế gói Combo/Addon dành riêng cho khách hàng hiện hữu với quy trình ký phụ lục hợp đồng hoặc thanh toán 1 chạm đơn giản.
  - Phối hợp gửi thông báo qua Email/Zalo ZNS cá nhân hóa đúng sản phẩm khách hàng đang thiếu.

### Bước 5: Đo lường tỷ lệ chuyển đổi và phản hồi khách hàng
  - Theo dõi Tỷ lệ mở rộng (Expansion Rate), Giá trị đơn hàng trung bình (AOV) và Tỷ lệ hủy gói sau khi nâng cấp.
  - Đảm bảo tỷ lệ hài lòng CSAT không bị sụt giảm khi đẩy mạnh hoạt động bán thêm.

## 5. Công thức & Quy tắc kiểm soát
- Quy tắc Chốt chặn an toàn: TUYỆT ĐỐI KHÔNG chào bán Upsell/Cross-sell khi khách hàng đang có ticket khiếu nại mở hoặc điểm CSAT gần nhất < 4/5.
- Chi phí bán thêm: Chi phí bán cho khách hàng cũ thường chỉ bằng 1/5 đến 1/3 chi phí tìm khách hàng mới (CAC), tỷ lệ thành công đạt 60-70% nếu đúng thời điểm.
- Tỷ lệ Expansion MRR mục tiêu: Đạt tối thiểu 20-30% tổng doanh thu mới hàng tháng đối với mô hình định kỳ.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Nhân viên vừa thấy khách có sự cố gọi lên tổng đài liền tranh thủ chào bán gói mới, gây phản cảm cực độ.
- [!] Ép bán sản phẩm không thực sự cần thiết với quy mô hiện tại của khách, dẫn đến khách hủy toàn bộ hợp đồng sau vài tháng.
- [!] Chính sách hoa hồng không thưởng cho Upsell/Cross-sell khiến đội ngũ phụ trách khách cũ không có động lực tư vấn mở rộng.

### Checklist đầu ra bắt buộc
- [ ] Ma trận Next-Best-Offer (ánh xạ sản phẩm hiện tại sang cơ hội Upsell/Cross-sell).
- [ ] Danh sách 5+ Dấu hiệu kích hoạt (Triggers) tích hợp cảnh báo trên CRM.
- [ ] Bộ kịch bản mở lời bán thêm/bán chéo qua Điện thoại, Zalo và Email.
- [ ] Quy trình xử lý nâng cấp/ký phụ lục nhanh gọn và bảng theo dõi Expansion Revenue.
