# NewCo Campaign Analysis: Growing New-Customer Sales

An end-to-end marketing analytics case study done in Excel, in the style of a BCG X client engagement. It analyzes one week of campaign data (500 customer interactions) to answer one question: **which campaign and channel should NewCo double down on to grow new-customer sales, and why?**

![Recommendation slide](images/recommendation_slide_preview.jpg)

## Business question

NewCo ran two one-week promotions offering the same 15% discount, each on Email, Instagram and Web Banner:

| Campaign | Creative style |
|---|---|
| **A** | Bold, informal, urgent ("15% OFF, don't miss out, ends today") |
| **B** | Minimalist, premium ("Exclusive Offer, 15% off your order") |

The client's top priority is **growing sales from new customers**. The analysis answers:

1. Which campaign performed better?
2. Which channel performed best?
3. Which campaign + channel combination should NewCo scale to grow new-customer sales, and why?

## Key findings

| Finding | Evidence |
|---|---|
| **Email is the best channel** | $7,909 of $14,660 total sales (54%). For new customers, 63% conversion vs 34% (Instagram) and 31% (Web Banner), p < 0.001 |
| **Campaign B wins total sales, mostly from existing customers** | $8,790 vs $5,870; 76% of B's sales come from existing customers |
| **Campaign A + Email is the top new-customer combo** | $2,124, which is 36% of all new-customer sales. A beats B on every channel for new customers ($3,727 vs $2,117) |
| **A's lead is mostly reach, not persuasion** | A had 138 new-customer visits vs 75 for B. Per visit, conversion is 43% vs 45% (p = 0.72) and sales per visit $27.01 vs $28.23 |
| **The two campaigns reached different audiences** | 63% of A's traffic was new customers vs 27% for B (p < 0.001), so A vs B is not a fair test |
| **Time on site separates buyers from non-buyers** | Buyers average 105 sec vs 42 sec; under 60 sec only 2% buy, at 60-90 sec 96% buy |

<p float="left">
  <img src="images/chart1_new_customer_sales_by_channel.png" width="32%" />
  <img src="images/chart2_sales_new_vs_existing.png" width="32%" />
  <img src="images/chart3_new_customer_conversion_by_channel.png" width="32%" />
</p>

### Recommendation

1. **Scale Email now.** It is the strongest channel for new customers on conversion, order value ($71.57) and sales per visit ($44.96).
2. **Use Campaign A's message for new-customer outreach, and confirm it with a randomized A / B / hybrid test** (about 339 visits per version), because A's current lead comes from reaching more new customers.
3. **Keep Campaign B for existing customers.**
4. **Shift Web Banner budget to Email in steps** while watching returns.

## Data

`data/Campaign_Data_Week1_Analysis_with_Followup_Answers.xlsx`, tab `Raw_Data`: 500 rows, one per interaction.

| Column | Description |
|---|---|
| Interaction ID | Unique ID (INT0001-INT0500) |
| Campaign Type | A or B |
| Channel | Email, Instagram, Web Banner |
| Customer Type | New or Existing |
| Converted (1=yes, 0=no) | Whether the customer purchased |
| Time on Site (seconds) | Time spent on the site |
| Sales ($) | Order value ($0 for non-buyers) |

The data has no dates, costs, customer IDs, products or repeat-purchase history.

## Repository structure

```
newco-campaign-analysis/
├── README.md
├── data/
│   └── Campaign_Data_Week1_Analysis_with_Followup_Answers.xlsx   # raw data and all analysis tabs
├── deliverables/
│   ├── NewCo_Campaign_Recommendation.pptx    # one-slide recommendation, native charts
│   └── NewCo_Campaign_Business_Report.docx   # full business report
├── images/                                  # charts used in the README and report
└── scripts/
    └── make_report_charts.py                # recreates the PNG charts from the workbook
```

### Workbook tabs

| Tab | What it contains |
|---|---|
| `Raw_Data` | Source data (500 interactions) |
| `Channel`, `Campaign` | Pivot tables of total sales |
| `New Customer Pivots` | Three pivots linked to a Customer Type slicer, with charts that follow the slicer |
| `Conversion_Summary` | Yes/No totals, time to conversion, revenue gap, retention proxy (live formulas) |
| `Customer_Conversion_Time` | Time on site and time to conversion per interaction |
| `Recommendation_Charts` | The three recommendation charts, built on formula tables |
| `Followup_Answers` | 13 senior-analyst follow-up questions answered with live formulas and significance tests |

## Methodology

1. **Explore.** Pivot tables of sales by channel, campaign and the combination of both.
2. **Segment.** A Customer Type slicer isolates new customers, which flips the winning campaign from B to A.
3. **Conversion analysis.** Conversion rates, time on site for buyers vs non-buyers, revenue per buyer and per interaction, and a retention proxy.
4. **Recommend.** One internal slide with three charts answering the client's question.
5. **Stress-test.** 13 follow-up questions covering statistical significance (chi-square), audience balance, order value, conversion vs basket decomposition, time-on-site thresholds, retargeting pool sizing, budget shift bounds and a test design with sample size. Each question is marked answerable or not, with the data needed to close the gap.

## How to reproduce in Excel

1. Open the workbook in Excel 2019 or Microsoft 365 (`MINIFS` and `MAXIFS` need these versions).
2. **Pivot tables:** click any cell in `Raw_Data` and choose Insert > PivotTable. Put Campaign Type in Rows, Channel in Columns and Sum of Sales ($) in Values.
3. **Slicer:** click inside the pivot and choose PivotTable Analyze > Insert Slicer > Customer Type. Use Report Connections to link it to every pivot, then select "New".
4. **Conversion and follow-up tabs:** every number is a live formula (`COUNTIFS`, `SUMIFS`, `AVERAGEIFS`, `CHITEST`, `CORREL`). Click any cell to see how it is built.
5. **Charts (optional):** `pip install pandas openpyxl matplotlib`, then run `python scripts/make_report_charts.py` from the repo root.

## Limitations

- One week and 500 interactions: enough for large effects such as Email, not for small ones such as A vs B.
- The campaigns reached different audiences, so the A vs B comparison is confounded.
- There are no dates, spend, customer IDs, product data or repeat purchases, so cost per new customer, lifetime value, retention and product questions can't be answered.
- Time on site is partly a result of buying (checkout takes time), not only a cause.

## Next steps

- Collect spend, dates, customer IDs and product data.
- Run a 2-4 week randomized Email test of A, B and a hybrid message for new customers.
- Track 30/60/90-day repeat purchases by campaign.

## Tools

Microsoft Excel (pivot tables, slicers, formulas, charts), PowerPoint, Python (pandas, matplotlib, SciPy for significance checks).
