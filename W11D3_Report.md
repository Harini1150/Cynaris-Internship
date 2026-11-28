:::writing{variant="document" id="78321"}

\# W11D3 — Apache Superset: Custom Dashboard for Stakeholders



\## 1. Project Information



\- \*\*Internship:\*\* Data Analyst Intern — 3 Months

\- \*\*Week:\*\* 11

\- \*\*Day:\*\* 3

\- \*\*Organization:\*\* Cynaris Solutions

\- \*\*Project:\*\* EDA on Indian Business Dataset

\- \*\*Git Branch:\*\* feat/w11d3-3m-harini



\## 2. Project Objective



The objective of this task is to develop an interactive business intelligence dashboard using Apache Superset to help stakeholders understand sales performance, category-wise revenue, sales trends, and geographical sales distribution.



\## 3. Tools and Technologies



\- Apache Superset

\- Docker and Docker Compose

\- Python

\- Pandas

\- PostgreSQL

\- Git and GitHub

\- Windows PowerShell

\- CSV Dataset



\## 4. Apache Superset Setup



1\. Started Docker Desktop.

2\. Verified the existing Superset containers using `docker ps -a`.

3\. Confirmed that the Superset application container was healthy.

4\. Accessed Apache Superset at http://localhost:8088.

5\. Logged in using the administrator account.

6\. Connected to the existing Cynaris Sales database.

7\. Enabled CSV file uploads in the database settings.



\## 5. Dataset Information



\- Dataset: indian\_business\_orders.csv

\- Database connection: Cynaris Sales

\- Schema: cynaris\_sales

\- Table: indian\_business\_orders

\- Total records: 1,500

\- Total columns: 17

\- Unique orders: 500

\- Invalid or missing order dates: 0

\- Analysis period: April 2018 to March 2019



The dataset was successfully imported into Apache Superset and registered as a physical dataset.



\## 6. Stakeholder Dashboard



\*\*Dashboard Name:\*\* Indian Business Sales - Stakeholder Dashboard



The dashboard contains five visualizations:



| Chart | Visualization Type | Purpose |

|---|---|---|

| Total Sales KPI | Big Number | Displays overall business revenue |

| Sales by Category | Bar Chart | Compares category-wise sales |

| Monthly Sales Trend | Line Chart | Visualizes sales trends over time |

| Sales Distribution | Pie Chart | Displays category-wise revenue contribution |

| Sales Details | Table | Presents city-wise and category-wise sales |



All five charts were created, saved, and arranged in a single stakeholder dashboard.



\## 7. Business KPI Results



| Metric | Result |

|---|---:|

| Total Sales | INR 431,502 |

| Total Profit | INR 23,955 |

| Total Orders | 500 |

| Profit Margin | 5.55% |

| Total Records | 1,500 |



\## 8. Category-wise Sales Analysis



| Category | Sales (INR) | Revenue Contribution |

|---|---:|---:|

| Electronics | 165,267 | 38.30% |

| Clothing | 139,054 | 32.23% |

| Furniture | 127,181 | 29.47% |

| Total | 431,502 | 100% |



Electronics is the highest revenue-generating category, followed by Clothing and Furniture.



\## 9. Monthly Sales Analysis



| Month | Sales (INR) |

|---|---:|

| April 2018 | 32,726 |

| May 2018 | 28,545 |

| June 2018 | 23,658 |

| July 2018 | 12,966 |

| August 2018 | 30,899 |

| September 2018 | 26,628 |

| October 2018 | 31,615 |

| November 2018 | 48,086 |

| December 2018 | 37,579 |

| January 2019 | 61,439 |

| February 2019 | 38,424 |

| March 2019 | 58,937 |



\## 10. Key Business Insights



\- Electronics contributes the highest revenue at 38.30%.

\- January 2019 recorded the highest monthly sales of INR 61,439.

\- July 2018 recorded the lowest monthly sales of INR 12,966.

\- The overall business profit margin is 5.55%.

\- Indore Electronics recorded sales of INR 28,867, the highest city-category combination in the analysis.

\- Stakeholders can use these insights to evaluate business performance and identify improvement opportunities.



\## 11. Python Analysis and Validation



The Python script `project\_task\_day3.py` was developed using Pandas to independently validate the dashboard calculations.



The script performs:



\- Dataset loading and inspection.

\- Date conversion and validation.

\- Total sales and profit calculations.

\- Unique order counting.

\- Profit margin calculation.

\- Category-wise sales aggregation.

\- Monthly sales aggregation.

\- Percentage contribution calculation.

\- City-wise and category-wise sales analysis.



The script executed successfully, and the category sales validation passed.



\## 12. Steps to Share the Dashboard with Stakeholders



1\. Open Apache Superset.

2\. Navigate to the Dashboards section.

3\. Open Indian Business Sales - Stakeholder Dashboard.

4\. Verify that all five charts display correctly.

5\. Publish the dashboard when it is ready for stakeholder access.

6\. Configure appropriate user roles and dataset permissions.

7\. Copy the dashboard URL.

8\. Share the URL with authorized stakeholders who can access the Superset server.

9\. Export the dashboard image for offline viewing.

10\. Share the PNG image through approved communication channels.



The localhost URL is accessible only from the local machine by default. Remote stakeholder access requires an appropriately configured and secured Superset deployment.



\## 13. Dashboard Evidence



The dashboard was exported as an image and converted to PNG format.



\*\*Evidence file:\*\* W11D3\_Superset\_Dashboard.png



!\[Apache Superset Stakeholder Dashboard](W11D3\_Superset\_Dashboard.png)



\## 14. Current Limitation



The Order Date column was initially imported into Superset as TEXT.



Although monthly sales were successfully calculated and validated using Python, monthly time aggregation in the Superset line chart requires further verification.



The exported dashboard contains the existing sales trend visualization.



\## 15. Git Version Control



Feature branch:



`feat/w11d3-3m-harini`



First commit:



`1c2aa53`



Commit message:



`feat: superset bi dashboard setup and charts`



Committed files:



\- project\_task\_day3.py

\- W11D3\_Superset\_Dashboard.png



\## 16. Learning Outcomes



\- Understood the fundamentals of business intelligence.

\- Learned to operate Apache Superset using Docker.

\- Imported CSV data into a connected database.

\- Created five different business visualizations.

\- Designed a stakeholder dashboard.

\- Validated business metrics using Python.

\- Understood dashboard sharing and access control.

\- Practiced Git-based project version control.



\## 17. Conclusion



The Apache Superset stakeholder dashboard was successfully developed using the Indian Business Dataset. It provides a visual overview of business revenue, category performance, sales trends, and geographical sales details.



Independent Python validation confirmed the key business metrics. The dashboard and supporting analysis demonstrate the practical application of business intelligence tools in data-driven decision-making.

:::

