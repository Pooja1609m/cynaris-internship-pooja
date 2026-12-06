# Week 7 Day 2 - Automated Exploratory Data Analysis

## 1. Dataset Overview

- Dataset: day5_sales.csv
- Records: 120
- Columns: 8
- Missing values: 0
- Duplicate rows: 0
- Total Sales: Rs. 37,20,000
- Total Profit: Rs. 5,76,000

## 2. Business Insights

1. Karnataka is the leading region, contributing Rs. 17,04,000 in sales.
2. Electronics is the highest-performing category, contributing Rs. 28,20,000 in sales.
3. The dataset contains no missing values or duplicate rows, making it suitable for further analysis.

## 3. Tools Used

### YData Profiling
Generated an interactive HTML report containing dataset statistics, variable information, distributions and data-quality details.

### SweetViz
Generated an interactive HTML report to explore feature distributions, correlations and relationships between variables.

### AutoViz
Generated multiple HTML visualizations, including scatterplots, categorical distributions, numerical distributions, heatmaps, time-series plots and violin plots.

## 4. AutoViz vs SweetViz Comparison (100 Words)

AutoViz and SweetViz both simplify exploratory data analysis by automatically generating visual reports. AutoViz creates multiple visualizations, including scatterplots, heatmaps, distribution plots, violin plots and time-series charts. It is useful for quickly exploring relationships and patterns across different variables. SweetViz produces a structured HTML report with feature statistics, distributions and comparisons, making it easier to review dataset characteristics in one place. AutoViz is more suitable for analysts who want a variety of individual charts, while SweetViz is convenient for presenting an organized overview. Both tools reduce manual coding and help identify useful patterns during initial data exploration.

## 5. Recommendation for Business Stakeholders

I recommend SweetViz for business stakeholders because its structured HTML report presents dataset statistics, distributions and comparisons in an organized and easy-to-review format. It helps non-technical users understand the data without examining many separate charts. AutoViz is recommended as a complementary tool for analysts who need a wider variety of visualizations to investigate patterns and relationships.

## 6. Reports Generated

- reports/ydata_profile_report.html
- reports/sweetviz_report.html
- reports/sales_amount/cat_var_plots.html
- reports/sales_amount/distplots_cats.html
- reports/sales_amount/distplots_nums.html
- reports/sales_amount/heatmaps.html
- reports/sales_amount/scatterplots.html
- reports/sales_amount/timeseries_plots.html
- reports/sales_amount/violinplots.html

## 7. Conclusion

Successfully integrated and executed YData Profiling, SweetViz and AutoViz on the sales dataset. Generated interactive HTML reports and identified key sales patterns to support business analysis.
