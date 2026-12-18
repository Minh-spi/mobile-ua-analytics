Mình đề xuất chốt kế hoạch toàn bộ dự án trước khi viết lại code. Mỗi bước phải có **mục tiêu, công việc, sản phẩm đầu ra và điều kiện hoàn thành** để tránh phân tích lan man hoặc trùng lặp.

# I. Tổng quan dự án

**Acquiring the Right Users — Growth Driver Analysis & User Acquisition Optimization**

Câu hỏi kinh doanh trung tâm:

> Làm thế nào để ứng dụng thu hút đúng người dùng, với chi phí hợp lý và giá trị kinh tế bền vững?

Toàn bộ dự án xoay quanh ba nhóm vấn đề:

| Nhóm | Câu hỏi |
|---|---|
| Acquisition Effectiveness | Có thu hút được người dùng hiệu quả không? |
| User Quality | Có thu hút đúng người dùng không? |
| Acquisition Economics | Giá trị người dùng mang lại có xứng đáng với chi phí không? |

# II. Quy trình thực hiện

```text
Business Understanding
         ↓
00. Data Extraction
         ↓
01. Data Profiling
         ↓
02. Initial EDA
         ↓
03. Data Cleaning & Transformation
         ↓
04. Business EDA
         ↓
05. Diagnostic Analysis
         ↓
06. Data Modeling
         ↓
07. Dashboard Development
         ↓
08. Recommendations
```

# III. Kế hoạch chi tiết từng bước

## Bước 00 — Data Extraction

**Mục tiêu:** Thu thập dữ liệu đầy đủ, bảo toàn thông tin nguồn.

### Công việc

- Tải 4 bảng gốc từ BigQuery.
- Giữ nguyên cấu trúc và mức độ chi tiết.
- Kiểm tra số dòng, số cột.
- Lưu schema và thông tin nguồn.
- Kiểm tra tính toàn vẹn sau khi tải.

### Đầu ra

```text
data/bronze/
├── cost_table.csv.gz
├── non_org_installs_report.csv.gz
├── in_app_events_report.csv.gz
├── ad_revenue_raw.csv.gz
└── schema/
```

**Điều kiện hoàn thành:** Dữ liệu tải về khớp với nguồn BigQuery.

---

## Bước 01 — Data Profiling

**Câu hỏi: Chúng ta đang có những gì?**

### 1. Table profiling

- Quy mô từng bảng.
- Khoảng thời gian.
- Một dòng đại diện cho điều gì (grain).
- Vai trò của từng bảng trong hoạt động kinh doanh.

### 2. Column profiling

- Tên và ý nghĩa từng trường.
- Kiểu dữ liệu.
- Số lượng giá trị phân biệt.
- Missing values.
- Cardinality.
- Min, max và các thống kê cơ bản.

### 3. Relationship profiling

- Candidate key.
- Primary key tiềm năng.
- Foreign key tiềm năng.
- Quan hệ 1–1, 1–N, N–N.
- Khả năng liên kết giữa các bảng.

### 4. Data quality profiling

- Duplicate.
- Invalid values.
- Inconsistent values.
- Referential integrity.
- Temporal integrity.

### Đầu ra

```text
01_data_profiling.ipynb
data_dictionary.csv
data_quality_report.csv
source_relationship_diagram
```

**Điều kiện hoàn thành:** Có thể giải thích từng bảng, từng trường và cách chúng liên hệ với nhau. Những trường chưa hiểu được ghi nhận riêng.

---

## Bước 02 — Initial EDA

**Câu hỏi: Dữ liệu đang có đặc điểm gì?**

Đây là bước khám phá trước khi can thiệp vào dữ liệu.

| Nhóm khám phá | Nội dung |
|---|---|
| Univariate | Phân phối từng biến |
| Bivariate | Quan hệ giữa hai biến |
| Multivariate | Quan hệ giữa nhiều biến |
| Temporal | Biến động theo ngày, tuần |
| Segmentation | Campaign, country, device, ad group |
| Event exploration | Các sự kiện và trình tự xuất hiện |
| Anomaly exploration | Những hiện tượng bất thường |

### Những vấn đề cần đặc biệt điều tra

- O1 thực chất đại diện cho điều gì?
- Có thể khôi phục country từ location ID không?
- Tại sao Creative ID trùng Ad Group ID?
- Một user có bao nhiêu installation ID?
- Một install có thể liên kết với bao nhiêu campaign?
- Doanh thu âm xuất phát từ sự kiện nào?
- Subscription renewal được ghi nhận như thế nào?
- Có sự kiện nào đủ điều kiện đo retention không?
- Tại sao có event xảy ra trước install?

### Đầu ra

```text
02_initial_eda.ipynb
data_issues.csv
```

**Điều kiện hoàn thành:** Hiểu đặc điểm dữ liệu và có danh sách vấn đề cần xử lý, kèm bằng chứng.

---

## Bước 03 — Data Cleaning & Transformation

**Câu hỏi: Cần xử lý gì để dữ liệu có thể sử dụng đáng tin cậy?**

Đây là bước chuyển từ Bronze sang Silver.

### 3.1. Cleaning

- Chuẩn hóa kiểu dữ liệu và thời gian.
- Chuẩn hóa tên trường.
- Xử lý missing theo ý nghĩa nghiệp vụ.
- Kiểm tra và xử lý duplicate.
- Xác minh mã địa lý.
- Xác minh doanh thu âm, refund.
- Xử lý các trường hợp sai thứ tự thời gian.
- Kiểm tra dữ liệu bất thường.

### 3.2. Transformation

- Xác định khóa người dùng và khóa lượt cài đặt.
- Liên kết install với các sự kiện.
- Xác định attribution.
- Tính số ngày kể từ khi install.
- Xác định cohort.
- Phân loại sự kiện.
- Phân loại nguồn doanh thu.
- Tạo các cờ kiểm soát chất lượng dữ liệu.

### 3.3. Validation

- Đối chiếu số dòng trước và sau xử lý.
- Kiểm tra thất thoát hoặc nhân bản doanh thu.
- Kiểm tra thất thoát chi phí.
- Kiểm tra tính toàn vẹn khóa.
- Kiểm tra attribution coverage.

### Đầu ra dự kiến

```text
data/silver/
├── ad_cost.parquet
├── installs.parquet
├── in_app_events.parquet
├── ad_revenue.parquet
└── data_quality.parquet
```

Ưu tiên giữ nguyên mức độ chi tiết của từng bảng để phục vụ nhiều hướng phân tích sau này.

**Điều kiện hoàn thành:** Dữ liệu đã được chuẩn hóa, có thể truy xuất nguồn gốc và giải thích được mọi thay đổi.

---

## Bước 04 — Business EDA

**Câu hỏi: Hoạt động kinh doanh đang diễn ra như thế nào?**

Từ đây mới chính thức phân tích theo ba nhóm nghiệp vụ UA.

### Nhóm A — Acquisition Effectiveness

| Khía cạnh | KPI |
|---|---|
| Khả năng tiếp cận | Impressions, CPM |
| Khả năng thu hút | Clicks, CTR, CPC |
| Khả năng chuyển đổi | Installs, CVR, IPM |
| Chi phí thu hút | Spend, CPI, CPA |
| Phân bổ ngân sách | Spend share, budget utilization nếu đủ dữ liệu |

Phân tích theo thời gian, campaign, ad group và thị trường.

### Nhóm B — User Quality

| Khía cạnh | KPI |
|---|---|
| Trải nghiệm ban đầu | First session length, first actions |
| Tương tác | Session và engagement nếu đủ dữ liệu |
| Dùng thử | Trial rate, trial conversion |
| Trả tiền | Paying rate, subscription rate |
| Duy trì đăng ký | Renewal, cancellation, churn |
| Tạo doanh thu quảng cáo | Ad revenue, ad format, ad placement |
| Giữ chân | D1/D7/D30 retention nếu đủ dữ liệu |

### Nhóm C — Acquisition Economics

| Khía cạnh | KPI |
|---|---|
| Giá trị người dùng | ARPU, ARPPU |
| Hiệu quả đầu tư | ROAS D0/D1/D7/D14/D30 |
| Cơ cấu doanh thu | IAA, subscription revenue share |
| Thu hồi chi phí | Payback period |
| Giá trị vòng đời | Observed LTV hoặc predicted LTV nếu đủ cơ sở |

### Phương pháp phân tích

Với mỗi nhóm, lần lượt xem xét:

1. Tổng thể.
2. Xu hướng theo thời gian.
3. Sự khác biệt giữa các phân khúc.
4. Sự khác biệt giữa các cohort.
5. Những điểm bất thường cần điều tra.

### Đầu ra

```text
04_business_eda.ipynb
kpi_dictionary.csv
business_findings.md
```

**Điều kiện hoàn thành:** Xác định được hoạt động nào đang tốt, hoạt động nào đang có vấn đề và mức độ ảnh hưởng.

---

## Bước 05 — Diagnostic Analysis

**Câu hỏi: Vì sao những vấn đề đó xảy ra?**

Không phân tích mọi thứ. Chỉ tập trung vào những vấn đề được phát hiện ở bước 04.

### Phương pháp

```text
Problem
   ↓
Metric decomposition
   ↓
Segment contribution
   ↓
Root cause hypothesis
   ↓
Validation
   ↓
Business impact
```

Ví dụ CPI tăng:

```text
CPI tăng
├── CPM tăng
├── CTR giảm
└── Install conversion giảm
```

Tiếp tục kiểm tra:

- Campaign nào?
- Thị trường nào?
- Ad group nào?
- Thời điểm nào?
- Do thay đổi cơ cấu phân bổ hay hiệu suất thực tế?
- Có phải vấn đề tracking không?

Ví dụ ROAS giảm:

```text
ROAS giảm
├── Chi phí thu hút tăng
│   ├── CPM
│   ├── CTR
│   └── CVR
│
└── Giá trị người dùng giảm
    ├── Ad revenue giảm
    └── Subscription revenue giảm
```

### Đầu ra

| Thành phần | Nội dung |
|---|---|
| Problem | Vấn đề |
| Evidence | Bằng chứng |
| Root cause | Nguyên nhân xác định được hoặc giả thuyết |
| Impact | Mức độ ảnh hưởng |
| Confidence | Độ tin cậy |
| Action | Hành động đề xuất |

```text
05_diagnostic_analysis.ipynb
diagnostic_report.md
```

**Điều kiện hoàn thành:** Mỗi vấn đề quan trọng đều có lời giải thích phù hợp với mức độ bằng chứng, hoặc xác định rõ dữ liệu còn thiếu để kiểm chứng.

---

## Bước 06 — Gold Layer & Data Modeling

**Câu hỏi: Tổ chức dữ liệu như thế nào để phục vụ phân tích và ra quyết định lâu dài?**

### Kiến trúc dự kiến

```text
                     Dim_Date
                         │
Dim_Campaign ─── Fact_Acquisition ─── Dim_Country
                         │
                    Dim_AdGroup

Dim_Date ─────── Fact_Install
Dim_Date ─────── Fact_Event
Dim_Date ─────── Fact_Revenue
```

### Công việc

- Thiết kế Star Schema.
- Xây dựng Fact và Dimension.
- Xác định relationship và cardinality.
- Tạo Date Table.
- Viết DAX Measures.
- Kiểm tra Filter Context.
- Đối chiếu KPI giữa Python và Power BI.

### Đầu ra

```text
data/gold/
measures.dax
data_model.md
```

**Điều kiện hoàn thành:** Các KPI nhất quán khi lọc theo thời gian, campaign, thị trường và cohort.

---

## Bước 07 — Dashboard Development

**Câu hỏi: Người làm UA cần nhìn thấy gì để ra quyết định?**

Xây dựng ba trang dashboard.

| Dashboard | Nội dung | Quyết định |
|---|---|---|
| Acquisition Performance | Hiệu quả quảng cáo, traffic, chi phí | Tối ưu campaign |
| User Quality & Monetization | Hành vi sau install và chất lượng user | Tối ưu đối tượng thu hút |
| Acquisition Economics | ROAS, cohort, unit economics | Phân bổ ngân sách |

Mỗi dashboard cần có:

- KPI overview.
- Xu hướng.
- Phân tích theo dimension.
- Drill-down.
- Bộ lọc.
- Cảnh báo bất thường.
- Thông tin về chất lượng và phạm vi dữ liệu.

### Đầu ra

```text
UA_Analytics.pbix
```

**Điều kiện hoàn thành:** Người xem có thể nhận diện vấn đề và tìm được phân khúc cần hành động.

---

## Bước 08 — Business Recommendations

**Câu hỏi: Sau khi phân tích, doanh nghiệp nên làm gì?**

### Nhóm giải pháp

| Nhóm | Hành động |
|---|---|
| Scale | Mở rộng những phân khúc hiệu quả |
| Maintain | Duy trì những phân khúc ổn định |
| Optimize | Cải thiện những phân khúc chưa hiệu quả |
| Pause | Tạm dừng những phân khúc kém hiệu quả |
| Investigate | Điều tra những vấn đề chưa đủ bằng chứng |

Mỗi đề xuất cần có:

- Vấn đề và bằng chứng.
- Hành động cụ thể.
- Đối tượng chịu trách nhiệm.
- Mức độ ưu tiên.
- Kỳ vọng tác động.
- KPI đánh giá.
- Kế hoạch thử nghiệm.

### Đầu ra

```text
recommendations.md
executive_summary.md
```

# IV. Cấu trúc thư mục cuối cùng

```text
ua-growth-analytics/
├── README.md
├── .gitignore
├── requirements.txt
│
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── notebooks/
│   ├── 00_download_bronze.ipynb
│   ├── 01_data_profiling.ipynb
│   ├── 02_initial_eda.ipynb
│   ├── 03_data_cleaning.ipynb
│   ├── 04_business_eda.ipynb
│   └── 05_diagnostic_analysis.ipynb
│
├── sql/
├── docs/
│   ├── data_dictionary.csv
│   ├── kpi_dictionary.csv
│   └── data_model.md
│
├── dashboard/
│   └── UA_Analytics.pbix
│
└── reports/
    ├── data_quality_report.csv
    ├── business_findings.md
    ├── diagnostic_report.md
    ├── recommendations.md
    └── executive_summary.md
```

# V. Phân biệt vai trò từng bước

Để tránh phức tạp hóa dự án, cần nhớ bản chất rất đơn giản:

| Bước | Bản chất |
|---|---|
| 00 | Lấy dữ liệu |
| 01 | Hiểu cấu trúc dữ liệu |
| 02 | Hiểu đặc điểm dữ liệu |
| 03 | Làm cho dữ liệu đáng tin cậy |
| 04 | Hiểu tình hình kinh doanh |
| 05 | Hiểu nguyên nhân |
| 06 | Tổ chức dữ liệu phục vụ báo cáo |
| 07 | Trực quan hóa để ra quyết định |
| 08 | Đề xuất hành động |

**Medallion là kiến trúc tổ chức dữ liệu, còn EDA và Diagnostic là phương pháp phân tích.** Hai thứ này bổ trợ cho nhau.

Từ giờ chúng ta sẽ đi theo kế hoạch này, hoàn thành và kiểm tra từng bước trước khi chuyển sang bước tiếp theo.

**Tên dự án chính thức:**

Acquiring the Right Users: Mobile App User Acquisition & Monetization Analytics

**Tên repository GitHub:**
```text
mobile-app-user-acquisition-analytics
```

**Description:**
```text
End-to-end mobile app user acquisition analytics exploring advertising performance, user quality, and monetization economics using SQL, Python, and Power BI.
```

**Topics:**
```text
user-acquisition, mobile-app-analytics, marketing-analytics, cohort-analysis, roas, monetization, python, sql, power-bi, medallion-architecture
```
