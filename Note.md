# Acquiring the Right Users
### Growth Driver Analysis & User Acquisition Optimization

> Dự án portfolio UA Analytics — phân tích cơ chế biến ngân sách thu hút người dùng thành giá trị kinh tế, theo hướng lấy người dùng làm trung tâm.

**Status:** Project definition & data architecture drafted. KPI dictionary, tracking plan, reference dataset, data modeling, dashboard và khuyến nghị tối ưu chưa hoàn thành.

## 1. Business context

Dự án nghiên cứu một mobile app có **Hybrid Monetization: In-App Advertising (IAA) + Subscription**. Mô hình được suy ra từ dữ liệu Mornhouse; chưa xác định được ứng dụng cụ thể, thể loại game hay chiến lược tăng trưởng thực tế của doanh nghiệp.

**Business question:** How can a mobile app optimize paid user acquisition to attract high-value users at sustainable acquisition costs?

Mục tiêu là xác định những yếu tố chi phối:
- **Connection Effectiveness:** Có thu hút được người dùng không?
- **Connection Quality:** Có thu hút đúng người dùng không?
- **Connection Economics:** Giá trị thu được có tương xứng với chi phí không?

## 2. Scope & methodology

UA trực tiếp tối ưu kênh, targeting, creative, campaign, bidding và ngân sách. UA theo dõi hành vi bên trong sản phẩm để đánh giá chất lượng người dùng; việc sửa gameplay, tính năng, onboarding và cơ chế monetization thuộc bộ phận sở hữu sản phẩm, trừ khi tổ chức phân công khác.

Phễu không phải mục tiêu nghiên cứu. Nó là mô hình đo lường các chuyển đổi do nhu cầu người dùng, giá trị sản phẩm, cơ chế kiếm tiền và tăng trưởng chi phối. Người dùng có thể bỏ bước, rời bỏ hoặc quay lại; các nhánh doanh thu có thể cùng tồn tại.

```mermaid
flowchart TD
    A[User Needs] --> E[User Journey]
    B[Value Proposition] --> E
    C[Business Model] --> E
    D[Growth Mechanism] --> E
    E --> F[Funnel and Growth Drivers]
    F --> G[Tracking / KPI / Data]
    G --> H[Analysis and Dashboards]
    H --> I[UA Optimization]
    I --> E
```

AARRR, RARRA, Bowtie và Growth Loops là các khung tham chiếu bổ trợ, không phải mô hình đã được Mornhouse xác nhận sử dụng.

## 3. Growth Driver Tree

```mermaid
flowchart TD
    A[Cohort ROAS] --> B[CPI]
    A --> C[Revenue per acquired install]
    B --> D[CPM]
    B --> E[CTR]
    B --> F[Click-to-install conversion]
    D --> G[Channel / Market / Auction]
    E --> H[Audience / Creative]
    F --> I[Store / Message / Friction]
    C --> J[Ad ARPU]
    C --> K[Subscription ARPU]
    J --> L[Activation / Engagement / Retention]
    J --> M[Ad impressions and value per impression]
    K --> N[Paywall / Trial / Direct purchase]
    K --> O[Renewal / Churn / Payment value]
```

Các nhánh là phân rã KPI và giả thuyết động lực, không mặc định là quan hệ nhân quả đã được chứng minh.

- ROAS = attributed revenue / ad spend
- CPI = ad spend / attributed installs
- ARPU (theo install cohort) = revenue / cohort installs
- ROAS = (Ad ARPU + Subscription ARPU) / CPI
- Trong phễu click-through khớp phạm vi: CPI = CPM / (1,000 × CTR × click-to-install CVR), với các tỷ lệ ở dạng thập phân.

Tử số và mẫu số phải thống nhất phạm vi attribution, cohort và cửa sổ đo lường. ROAS trên 100% không đồng nghĩa lợi nhuận ròng.

## 4. Business questions

| ID | Business question | Decision |
|---|---|---|
| BQ01 | Chiến dịch hoạt động hiệu quả đến mức nào? | Theo dõi volume, spend và conversion |
| BQ02 | Yếu tố nào chi phối chi phí và khả năng chuyển đổi? | Điều chỉnh channel, creative, targeting |
| BQ03 | Nguồn nào thu hút người dùng chất lượng hơn? | Ưu tiên nguồn acquisition phù hợp |
| BQ04 | Hành vi nào liên hệ với retention và monetization? | Đề xuất thử nghiệm UA hoặc phối hợp Product |
| BQ05 | Nguồn doanh thu nào đóng góp nhiều nhất? | Đánh giá revenue mix và user value |
| BQ06 | Yếu tố nào chi phối ROAS và payback? | Đánh giá unit economics theo cohort |
| BQ07 | Nên scale, maintain, optimize hay pause ở đâu? | Phân bổ ngân sách và đo tác động sau thay đổi |

## 5. Reference user journey

```mermaid
flowchart TD
    U[Potential users] --> A[Ad exposure]
    A --> C[Ad interaction / Store visit]
    C --> I[Install / First open]
    U --> I
    I --> E[Activation and product usage]
    E --> S[Sessions / Returning activity]
    S --> E
    E --> AD[In-app ad consumption]
    AD --> AR[Ad revenue]
    E --> P[Paywall]
    P --> T[Trial]
    P --> D[Direct paid subscription]
    T --> D
    T --> TC[Trial cancellation or churn]
    D --> R[Renewal]
    D --> CH[Subscription churn]
    D --> SR[Subscription revenue]
    R --> SR
    AR --> V[Cohort economics]
    SR --> V
```

Đây là hành trình tham chiếu phục vụ tracking, không phải luồng bắt buộc hay bằng chứng về từng đường đi thực tế. Quảng cáo dùng để thu hút người dùng khác với quảng cáo hiển thị bên trong app để tạo doanh thu.

## 6. Three dashboard architecture

| Dashboard | Phạm vi | KPI chủ đạo | Quyết định |
|---|---|---|---|
| 1. Acquisition Performance | Trước cài đặt | Spend, impressions, reach, CPM, CTR, CPC, CVR, installs, CPI | Kênh, thị trường, chiến dịch, targeting, creative |
| 2. User Quality & Behavior | Sau cài đặt | Activation rate, sessions, D1/D7/D30 retention, trial conversion, payer rate, renewal, churn | Chất lượng nguồn người dùng; vấn đề cần phối hợp Product |
| 3. Acquisition Economics | Xuyên suốt | Ad ARPU, subscription ARPU, CPA, cohort ROAS, LTV/CAC, payback | Scale, maintain, optimize, pause |

Attribution & Data Quality là lớp kiểm soát xuyên suốt ba dashboard, không bắt buộc trở thành dashboard nghiệp vụ thứ tư. KPI trong bảng là thiết kế lý tưởng; chỉ triển khai KPI có đủ dữ liệu và định nghĩa hợp lệ.

## 7. Ideal reference dataset

| Table | Grain | Nội dung chính |
|---|---|---|
| dim_app | 1 app | Platform, access model, monetization model |
| dim_campaign | 1 campaign | Channel, objective, campaign metadata |
| dim_ad_group | 1 ad group | Targeting, bidding, campaign key |
| dim_creative | 1 creative | Hook, concept, format, ad group key |
| dim_user | 1 pseudonymous user | User key, segment, permitted attributes |
| fact_ad_performance | Date × ad × market | Impressions, clicks, spend |
| fact_touchpoints | 1 observable touchpoint | Timestamp, touchpoint type, campaign, permitted pseudonymous key |
| fact_installs | 1 installation | Installation key, install date, attribution |
| fact_sessions | 1 session | Installation key, start/end, duration |
| fact_events | 1 in-app event | Event name, timestamp, installation key, attributes |
| fact_subscriptions | 1 subscription event | Trial, conversion, renewal, churn, refund, revenue |
| fact_ad_revenue | 1 ad revenue event | Installation key, event date, format, revenue |

Đây là schema học tập do dự án đề xuất. Touchpoint cấp cá nhân chỉ có khi được phép thu thập và liên kết; không giả định mọi impression/click đều có user ID. Khi xây Power BI, cần thêm dimension ngày, thị trường và khóa phù hợp; tránh join nhiều fact ở grain thô gây nhân bản chi phí hoặc doanh thu.

## 8. Mornhouse case study (existing data)

**Source:** BigQuery, `mornhouse-test-environment.test_app_dataset`. Dữ liệu có dấu hiệu thay thế định danh (mock_app_id, mock_campaign...), chưa xác minh độc lập là dữ liệu kinh doanh thật hoặc quyền công bố.

Kỳ quan sát: 01/06/2026–26/07/2026.

| Input file | Rows | Columns | Grain |
|---|---:|---:|---|
| acquisition.csv | 17,530 | 10 | Cohort date × app × campaign × country |
| cohort_performance.csv | 10,708 | 16 | Cohort date × app × campaign × country |
| creative_performance.csv | 29,786 | 18 | Cohort date × app × campaign × country × ad group × creative × ad type |
| data_quality.csv | 884 | 7 | Audit section × report date × media source × audit status |

Kết quả audit các CSV đã thực hiện trước đó:
- 329,016 installs Google Ads có Campaign ID; 5,832 trial users; 415 converted trial users; 424 paying subscribers quan sát được.
- Tổng chi phí quảng cáo 20,575.41 USD; doanh thu liên kết hợp lệ 26,208.89 USD (IAA 13,144.69 USD; subscription 13,064.20 USD). Phạm vi chi phí và doanh thu chưa hoàn toàn khớp; không dùng phép chia hai tổng này làm ROAS chuẩn.
- 86% spend khớp installs theo ngày, app, campaign, country; 97.21% installs có Campaign ID khớp.
- 76.04% installs có Campaign ID thiếu Creative ID; tất cả Creative ID hiện diện trùng Ad Group ID. Không suy luận hiệu quả nội dung quảng cáo.
- Mã quốc gia O1 tập trung 97.63% chi phí Cost only; chưa xác định ý nghĩa. Giữ mã NA của Namibia khi nhập CSV.
- Ba bảng nghiệp vụ khớp tổng installs và revenue (sai số làm tròn nhỏ); không cộng lặp metric giữa các fact.
- Thiếu session đầy đủ, retention người dùng, referral và creative metadata; subscription churn không thay thế user churn.
- CSV creative thiếu cost ở cấp ad group/creative; bảng cost gốc có adset_id nhưng cần kiểm định thêm trước khi nối.
- Phải loại cohort chưa đủ tuổi khỏi cả tử số và mẫu số của ROAS D7/D14/D30; NULL không phải 0. Không cộng distinct_ids theo ngày để suy ra unique users toàn kỳ.

### Data model dự kiến cho Mornhouse

- Fact UA Performance: kết hợp acquisition với cohort bằng khóa cùng grain, giữ cả Cost only và Install only.
- Fact Ad Group: dữ liệu quality chi tiết từ creative_performance, tách khỏi fact chính.
- Fact Data Quality: dùng report date riêng, không nối Campaign/Country khi không có khóa.
- Shared dimensions: cohort date, app, campaign, country; dim ad group cho fact chi tiết.
- Phân tích ROAS trên phạm vi matched, báo cáo thêm coverage và sensitivity khi gồm unmatched cost. Chưa tự động quy chi phí O1 cho từng quốc gia.

## 9. Roadmap

- [x] Xác định phạm vi UA và business model.
- [x] Phác thảo Growth Driver Tree, business questions và 3 dashboard.
- [x] Phác thảo cấu trúc ideal dataset.
- [ ] KPI Dictionary & Tracking Plan: định nghĩa, công thức, grain, event, window, data source và decision.
- [ ] Tạo ideal reference dataset (synthetic, tách biệt Mornhouse, có data dictionary).
- [ ] SQL/ETL và kiểm định dữ liệu tham chiếu.
- [ ] Power BI data modeling và DAX measures.
- [ ] Xây dựng, kiểm thử 3 dashboard.
- [ ] Diagnostic analysis & recommendations, giả thuyết, kế hoạch thử nghiệm và KPI đánh giá.
- [ ] Áp dụng phương pháp vào Mornhouse, điều chỉnh theo data gaps và xác minh quyền công bố trước khi đưa vào portfolio.

**Next step:** KPI Dictionary & Tracking Plan, sau đó tạo dataset tham chiếu nhất quán để học nghiệp vụ đầy đủ. Không ghép dữ liệu mô phỏng với Mornhouse để lấp các trường bị thiếu.

## 10. Deliverables & proposed stack

- README / business case / growth driver tree.
- Data dictionary, tracking plan và synthetic reference CSV.
- SQL scripts, data quality checks và Power Query transformations.
- Power BI report (.pbix) gồm 3 trang nghiệp vụ.
- Insight & recommendations: bằng chứng, giả thuyết, hành động, cách đánh giá tác động.

Stack dự kiến: BigQuery SQL, Power Query, Power BI / DAX. Có thể dùng Python để tạo synthetic data và kiểm định. Đây là kế hoạch triển khai, chưa phải danh sách artifact đã hoàn thành.
