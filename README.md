#### **SWYNEX – Analyze Sales and Margins**



###### **Project Overview**

This project focuses on analyzing retail sales data to understand sales performance, gross profit, and profit margins across different months, regions, and product categories.



The project uses Python for data cleaning, data analysis, and visualization. Excel reports are also generated to present the analysis results.



###### **Objectives**

* Clean and preprocess raw retail sales data.
* Identify missing values, duplicate records, and invalid dates.
* Calculate net sales, total cost, gross profit, and gross margin.
* Perform monthly, region-wise, and category-wise analysis.
* Analyze returned transactions.
* Generate charts and Excel reports.



###### **Tools and Technologies**

* Python
* Pandas
* Matplotlib
* OpenPyXL
* Microsoft Excel
* VS Code



###### **Project Structure**



SWYNEX-Analyze-Sales-and-Margins/

│

├── input/

│   ├── retail-sales-raw.csv

│   ├── data-dictionary.csv

│   └── analysis-template.xlsx

│

├── output/

│   ├── cleaned\_sales\_data.csv

│   ├── monthly\_analysis.csv

│   ├── region\_analysis.csv

│   ├── category\_analysis.csv

│   ├── sales\_analysis\_report.xlsx

│   ├── final\_analysis\_report.xlsx

│   └── charts/

│

├── validation/

│   └── validation-template.csv

│

├── analysis.py

├── README.md

└── requirements.txt





###### **Data Cleaning**

* Initial dataset contained 525 rows and 8 columns.
* Identified 10 missing unit price values.
* Identified 25 duplicate records.
* Identified 12 invalid dates.
* Standardized inconsistent category names.
* Final cleaned dataset contained 483 rows with no missing values or duplicates.

###### 

###### **Key Analysis Results**

* Total Net Sales: 699,180
* Total Cost: 454,517.12
* Total Gross Profit: 244,662.88
* Overall Gross Margin: 34.99%



###### **Key Insights**

* West region generated the highest net sales.
* Home category generated the highest sales and gross profit.
* March recorded the highest monthly sales.
* February recorded the highest gross margin.



###### **Visualizations**

**The project includes:**

* Monthly Sales Chart
* Region-wise Sales Chart
* Category-wise Sales Chart
* Category-wise Gross Profit Chart



###### **How to Run the Project**



1\. Clone this repository.

2\. Install the required Python libraries.

3\. Run the Python script.



pip install -r requirements.txt

python analysis.py



Author

Bhavika Patil



B.Sc. Data Science Student

