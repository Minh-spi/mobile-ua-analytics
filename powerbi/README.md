# 08 — Power BI: Mobile App User Acquisition & Monetization Analytics

## Mở report

1. Giải nén để thư mục `powerbi/` nằm cùng cấp với `gold/` của dự án. Không di chuyển rời `UA.Report` hoặc `UA.SemanticModel`.
2. Đóng Power BI Desktop trước khi cấu hình. Từ terminal ở thư mục gốc dự án, chạy:

   ```powershell
   python powerbi/setup_powerbi.py
   ```

   Nếu Gold nằm nơi khác: `python powerbi/setup_powerbi.py --gold-data "D:\path\to\gold\data"`.

   Script dùng PyArrow (đã dùng ở bước 07), cập nhật đường dẫn nguồn trong semantic model và tạo một bản tương đương của dim_date với kiểu DATE trong `powerbi/_local/` để tránh vấn đề precision timestamp giữa Parquet reader. Không sửa Gold.

3. Mở `powerbi/ua_analytics.pbip` bằng Power BI Desktop bản mới. Nếu bản Desktop hiện thông báo yêu cầu bật Power BI Project / enhanced report format, vào File → Options and settings → Options → Preview features, bật tính năng tương ứng rồi khởi động lại. Nếu chưa có cache dữ liệu, Home → Refresh (nếu cần Transform data → Close & Apply). Chấp nhận kết nối tới file Gold trên máy bạn.
4. Tùy chọn: View → Themes → Browse for themes → chọn `ua_theme.json`. Save. Sau khi xác nhận đúng dữ liệu, nếu muốn một file đơn: File → Save as → Power BI Desktop file (.pbix).

## Ba trang báo cáo

| Trang | Phạm vi | Quyết định |
|---|---|---|
| 01 Acquisition | Chi phí, tagged installs, CPI, CTR và CPC theo tuần/campaign; source coverage độc lập | Campaign nào tiêu nhiều ngân sách; CPI tăng ở đâu; thiếu attribution bao nhiêu |
| 02 User Quality | D7 đủ tuổi: ad event rate, ad positive rate, trial start, observed trial conversion, paid subscription | Traffic tạo giá trị ra sao; campaign nào thay đổi cơ cấu |
| 03 Monetization | ROAS, ARPI, recorded revenue net refund; D0/D7/D14/D30 trên cùng tập mature D30; campaign spend gap | Chọn nhóm cần review theo horizon và quy mô; không coi ROAS là lợi nhuận |

Các slicer dùng tuần cohort UTC, campaign và ad group. Slicers campaign/ad group chỉ filter fact_ua_daily; biểu đồ nguồn và source attribution coverage chỉ chịu filter thời gian. Các visual native có thể tương tác/cross-filter. D7 và D30 ở card dùng mature set riêng; đường xu hướng ghi same D30 cohort dùng cùng tập đủ D30.

## Kiểm định trên Power BI Desktop

Mở `expected_kpis.csv`, bỏ toàn bộ filter, đối chiếu các KPI (chi tiết decimal tỷ lệ trong CSV, khi hiển thị là phần trăm). Các mốc chính:
- Spend: 20,575.41 USD; tagged installs: 329,016; all recorded installs: 777,724.
- CPI: 0.0625 USD; CTR: 3.9185%; source coverage toàn bộ nguồn: 42.30%.
- D7: 310,492 eligible installs; ad positive rate 69.68%; trial start rate 1.78%; paid subscription rate 0.086%; ROAS 100.75%.
- D30: 185,477 eligible installs; revenue 14,670.15 USD; ROAS 119.14%.
- Same D30 cohort: D0 55.33%, D7 95.56%, D14 109.25%, D30 119.14%.

Kiểm định filter campaign không làm thay đổi all recorded installs/source coverage. Kiểm tra ROAS D30 trả blank khi chọn các ngày chưa đủ D30. Không cộng các mốc cumulative revenue.

## Giới hạn và fallback

Đây là PBIP/PBIR + TMSL được tạo ngoại tuyến, không phải PBIX đã mở/refresh trong Desktop. Kiểm tra cấu trúc JSON, schema cột, field bindings, relationship keys, layout bounds và số liệu kỳ vọng đã thực hiện bằng Python. Không có Power BI Desktop/Analysis Services trên môi trường tạo; chưa chạy native schema validator, DAX hoặc render Power BI. Nếu Desktop báo không tải được project, gửi nguyên văn lỗi để sửa; có thể fallback tạo PBIX trắng, Get Data → Parquet nạp 5 file Gold và thiết lập 4 quan hệ 1:N một chiều theo Gold ERD. Công thức đầy đủ nằm ở gold/docs/kpi_definitions.md, measure dùng trong project nằm ở UA.SemanticModel/model.bim.

Gold có dữ liệu tổng hợp; không công khai nếu chưa xác nhận quyền sử dụng dataset. Khi commit mã nguồn vào GitHub, tránh cache .pbi và đường dẫn cá nhân; chạy `python powerbi/setup_powerbi.py --reset` khi Power BI đã đóng để khôi phục path mẫu. Chạy lại setup trước khi refresh. Không commit _local hay PBIX nếu không cần.

Nguồn chính thức: https://learn.microsoft.com/power-bi/developer/projects/projects-report ; https://learn.microsoft.com/power-bi/developer/projects/projects-dataset ; https://learn.microsoft.com/power-query/connectors/parquet ; https://learn.microsoft.com/power-bi/guidance/star-schema.
