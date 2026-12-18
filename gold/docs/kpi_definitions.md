# KPI definitions — Gold Layer

Scope: cohort date UTC, Google Ads with campaign and ad group. All source coverage is a separate fact.
Keep cost-only and install-only groups. Missing records are not confirmed zero activity; observed CPI/ROAS are partial attribution measures.
Import all five Parquet tables, set relationships as in erd.png (one-to-many, single direction). Set date as Date type and date_key as whole number; ad_group_id/source_key as text.
Use separate source coverage visual; campaign filters do not propagate to fact_install_source_daily.
Percentage measures use decimal ratios; format as Percentage in Power BI. USD measures use USD formatting.
Never sum different cumulative horizons. For D0/D7/D14/D30 curve on the same cohorts, filter dim_date[mature_d30] = TRUE.

## Acquisition and source coverage

Create each measure separately (New measure):

```dax
Spend = SUM(fact_ua_daily[spend_usd])
Impressions = SUM(fact_ua_daily[impressions])
Clicks = SUM(fact_ua_daily[clicks])
Tagged Installs = SUM(fact_ua_daily[installs])
CTR = DIVIDE([Clicks], [Impressions])
CPC = DIVIDE([Spend], [Clicks])
CPM = 1000 * DIVIDE([Spend], [Impressions])
Observed Installs per Click = DIVIDE([Tagged Installs], [Clicks])
Observed CPI = IF([Spend] > 0, DIVIDE([Spend], [Tagged Installs]))
All Recorded Installs = SUM(fact_install_source_daily[installs])
Source Tagged Installs = CALCULATE([All Recorded Installs], KEEPFILTERS(dim_install_source[attribution_status] = "Campaign and ad group present"))
Source Attribution Coverage = DIVIDE([Source Tagged Installs], [All Recorded Installs])
```

## Cohort and monetization

### D0

```dax
Eligible Spend D0 = SUM(fact_ua_daily[eligible_spend_d0])
Eligible Installs D0 = SUM(fact_ua_daily[eligible_installs_d0])
Ad Revenue D0 = SUM(fact_ua_daily[ad_revenue_usd_d0])
Subscription Revenue D0 = SUM(fact_ua_daily[subscription_revenue_usd_d0])
Revenue D0 = IF(NOT ISBLANK([Eligible Spend D0]), [Ad Revenue D0] + [Subscription Revenue D0])
ROAS D0 = DIVIDE([Revenue D0], [Eligible Spend D0])
ARPI D0 = DIVIDE([Revenue D0], [Eligible Installs D0])
CPI D0 = IF([Eligible Spend D0] > 0, DIVIDE([Eligible Spend D0], [Eligible Installs D0]))
Ad Positive Rate D0 = DIVIDE(SUM(fact_ua_daily[ad_positive_users_d0]), [Eligible Installs D0])
Trial Start Rate D0 = DIVIDE(SUM(fact_ua_daily[trial_users_d0]), [Eligible Installs D0])
Observed Trial Conversion D0 = DIVIDE(SUM(fact_ua_daily[converted_after_trial_users_d0]), SUM(fact_ua_daily[trial_users_d0]))
Paid Subscription Rate D0 = DIVIDE(SUM(fact_ua_daily[paid_subscription_users_d0]), [Eligible Installs D0])
Ad Spend Gap D0 = IF(NOT ISBLANK([Eligible Spend D0]), [Eligible Spend D0] - [Revenue D0])
```

### D7

```dax
Eligible Spend D7 = SUM(fact_ua_daily[eligible_spend_d7])
Eligible Installs D7 = SUM(fact_ua_daily[eligible_installs_d7])
Ad Revenue D7 = SUM(fact_ua_daily[ad_revenue_usd_d7])
Subscription Revenue D7 = SUM(fact_ua_daily[subscription_revenue_usd_d7])
Revenue D7 = IF(NOT ISBLANK([Eligible Spend D7]), [Ad Revenue D7] + [Subscription Revenue D7])
ROAS D7 = DIVIDE([Revenue D7], [Eligible Spend D7])
ARPI D7 = DIVIDE([Revenue D7], [Eligible Installs D7])
CPI D7 = IF([Eligible Spend D7] > 0, DIVIDE([Eligible Spend D7], [Eligible Installs D7]))
Ad Positive Rate D7 = DIVIDE(SUM(fact_ua_daily[ad_positive_users_d7]), [Eligible Installs D7])
Trial Start Rate D7 = DIVIDE(SUM(fact_ua_daily[trial_users_d7]), [Eligible Installs D7])
Observed Trial Conversion D7 = DIVIDE(SUM(fact_ua_daily[converted_after_trial_users_d7]), SUM(fact_ua_daily[trial_users_d7]))
Paid Subscription Rate D7 = DIVIDE(SUM(fact_ua_daily[paid_subscription_users_d7]), [Eligible Installs D7])
Ad Spend Gap D7 = IF(NOT ISBLANK([Eligible Spend D7]), [Eligible Spend D7] - [Revenue D7])
```

### D14

```dax
Eligible Spend D14 = SUM(fact_ua_daily[eligible_spend_d14])
Eligible Installs D14 = SUM(fact_ua_daily[eligible_installs_d14])
Ad Revenue D14 = SUM(fact_ua_daily[ad_revenue_usd_d14])
Subscription Revenue D14 = SUM(fact_ua_daily[subscription_revenue_usd_d14])
Revenue D14 = IF(NOT ISBLANK([Eligible Spend D14]), [Ad Revenue D14] + [Subscription Revenue D14])
ROAS D14 = DIVIDE([Revenue D14], [Eligible Spend D14])
ARPI D14 = DIVIDE([Revenue D14], [Eligible Installs D14])
CPI D14 = IF([Eligible Spend D14] > 0, DIVIDE([Eligible Spend D14], [Eligible Installs D14]))
Ad Positive Rate D14 = DIVIDE(SUM(fact_ua_daily[ad_positive_users_d14]), [Eligible Installs D14])
Trial Start Rate D14 = DIVIDE(SUM(fact_ua_daily[trial_users_d14]), [Eligible Installs D14])
Observed Trial Conversion D14 = DIVIDE(SUM(fact_ua_daily[converted_after_trial_users_d14]), SUM(fact_ua_daily[trial_users_d14]))
Paid Subscription Rate D14 = DIVIDE(SUM(fact_ua_daily[paid_subscription_users_d14]), [Eligible Installs D14])
Ad Spend Gap D14 = IF(NOT ISBLANK([Eligible Spend D14]), [Eligible Spend D14] - [Revenue D14])
```

### D30

```dax
Eligible Spend D30 = SUM(fact_ua_daily[eligible_spend_d30])
Eligible Installs D30 = SUM(fact_ua_daily[eligible_installs_d30])
Ad Revenue D30 = SUM(fact_ua_daily[ad_revenue_usd_d30])
Subscription Revenue D30 = SUM(fact_ua_daily[subscription_revenue_usd_d30])
Revenue D30 = IF(NOT ISBLANK([Eligible Spend D30]), [Ad Revenue D30] + [Subscription Revenue D30])
ROAS D30 = DIVIDE([Revenue D30], [Eligible Spend D30])
ARPI D30 = DIVIDE([Revenue D30], [Eligible Installs D30])
CPI D30 = IF([Eligible Spend D30] > 0, DIVIDE([Eligible Spend D30], [Eligible Installs D30]))
Ad Positive Rate D30 = DIVIDE(SUM(fact_ua_daily[ad_positive_users_d30]), [Eligible Installs D30])
Trial Start Rate D30 = DIVIDE(SUM(fact_ua_daily[trial_users_d30]), [Eligible Installs D30])
Observed Trial Conversion D30 = DIVIDE(SUM(fact_ua_daily[converted_after_trial_users_d30]), SUM(fact_ua_daily[trial_users_d30]))
Paid Subscription Rate D30 = DIVIDE(SUM(fact_ua_daily[paid_subscription_users_d30]), [Eligible Installs D30])
Ad Spend Gap D30 = IF(NOT ISBLANK([Eligible Spend D30]), [Eligible Spend D30] - [Revenue D30])
```

## Limits
- Revenue is reported, not profit or lifetime LTV; refunds already included in subscription revenue.
- Dn is cumulative calendar-day cohort window. Immature cohorts are NULL. Positive ad event is not retention.
- Trial conversion is installation-level observed sequence, not a completed-trial survival rate.
- No creative or country ROAS due to inconsistent/missing matching. No claims of causal impact.
- Candidate duplicate revenue can be subtracted for sensitivity only; never add refund or candidate revenue to total.
- Microsoft: https://learn.microsoft.com/power-bi/guidance/star-schema ; https://learn.microsoft.com/dax/divide-function-dax