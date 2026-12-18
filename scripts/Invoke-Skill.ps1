<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-upsell-crosssell-expansion.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-upsell-crosssell-expansion'
)

$ErrorActionPreference = 'Stop'
$SkillId = '190'
$SkillSlug = 'sls-upsell-crosssell-expansion'
$RepoUrl = 'https://github.com/vbc-official/sls-upsell-crosssell-expansion.git'

$RequiredInputs = @(
    @{ Field = 'Ma trận sản phẩm (Product Matrix)'; Detail = 'Các gói nâng cấp (Upsell path) và các sản phẩm/phụ kiện đi kèm hợp lý (Cross-sell bundles).' },
    @{ Field = 'Dữ liệu hành vi & Mức sử dụng'; Detail = 'Khách hàng đạt >= 80% hạn mức gói hiện tại, tần suất mua lặp lại cao, hoặc điểm CSAT/NPS cao.' },
    @{ Field = 'Lịch sử mua hàng & Sự cố'; Detail = 'Kiểm tra khách có đang gặp khiếu nại chưa giải quyết xong không (cấm bán thêm khi khách đang bức xúc).' },
    @{ Field = 'Ưu đãi dành riêng cho khách cũ'; Detail = 'Chính sách giá tri ân, miễn phí chuyển đổi hoặc dùng thử tính năng cao cấp.' }
)
$Checklist = @(
    'Ma trận Next-Best-Offer (ánh xạ sản phẩm hiện tại sang cơ hội Upsell/Cross-sell).',
    'Danh sách 5+ Dấu hiệu kích hoạt (Triggers) tích hợp cảnh báo trên CRM.',
    'Bộ kịch bản mở lời bán thêm/bán chéo qua Điện thoại, Zalo và Email.',
    'Quy trình xử lý nâng cấp/ký phụ lục nhanh gọn và bảng theo dõi Expansion Revenue.'
)

$WorkflowSteps = @(
    @{ Step = 'Xây dựng Ma trận sản phẩm tiếp nối (Next-Best-Offer Matrix)'; Actions = @('Lập bảng ánh xạ: Khách đang dùng Sản phẩm A có xu hướng cần Sản phẩm B (Cross-sell) hoặc Gói A+ (Upsell) vào thời điểm nào.', 'Định lượng lợi ích cộng thêm (ví dụ: mua kèm giúp tiết kiệm 15% hoặc tự động hóa thêm bước X).') },
    @{ Step = 'Thiết lập bộ Dấu hiệu kích hoạt (Expansion Triggers)'; Actions = @('Xác định các sự kiện vàng để mở lời: Khách đạt 80-90% dung lượng/hạn mức, khách mở thêm chi nhánh, khách vừa chấm điểm NPS 9-10, hoặc vừa hoàn thành Onboarding thành công.', 'Thiết lập cảnh báo tự động trên CRM báo cho AM/CSKH khi khách hàng chạm các dấu hiệu này.') },
    @{ Step = 'Soạn kịch bản tiếp cận tư vấn tự nhiên (Value-first Pitch)'; Actions = @('Mở đầu bằng việc ghi nhận kết quả tốt của khách hàng hiện tại thay vì vào thẳng việc chào mua.', 'Chỉ ra giới hạn hoặc cơ hội bị bỏ lỡ nếu giữ nguyên gói cũ, sau đó đề xuất dùng thử (Free Trial) hoặc gói nâng cấp như một giải pháp hỗ trợ tăng trưởng.') },
    @{ Step = 'Triển khai chiến dịch Bundle và Ưu đãi thành viên'; Actions = @('Thiết kế gói Combo/Addon dành riêng cho khách hàng hiện hữu với quy trình ký phụ lục hợp đồng hoặc thanh toán 1 chạm đơn giản.', 'Phối hợp gửi thông báo qua Email/Zalo ZNS cá nhân hóa đúng sản phẩm khách hàng đang thiếu.') },
    @{ Step = 'Đo lường tỷ lệ chuyển đổi và phản hồi khách hàng'; Actions = @('Theo dõi Tỷ lệ mở rộng (Expansion Rate), Giá trị đơn hàng trung bình (AOV) và Tỷ lệ hủy gói sau khi nâng cấp.', 'Đảm bảo tỷ lệ hài lòng CSAT không bị sụt giảm khi đẩy mạnh hoạt động bán thêm.') }
)
$Rules = @(
    'Quy tắc Chốt chặn an toàn: TUYỆT ĐỐI KHÔNG chào bán Upsell/Cross-sell khi khách hàng đang có ticket khiếu nại mở hoặc điểm CSAT gần nhất < 4/5.',
    'Chi phí bán thêm: Chi phí bán cho khách hàng cũ thường chỉ bằng 1/5 đến 1/3 chi phí tìm khách hàng mới (CAC), tỷ lệ thành công đạt 60-70% nếu đúng thời điểm.',
    'Tỷ lệ Expansion MRR mục tiêu: Đạt tối thiểu 20-30% tổng doanh thu mới hàng tháng đối với mô hình định kỳ.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kịch bản bán thêm (Upsell) và bán chéo (Cross-sell) khách hàng cũ'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
