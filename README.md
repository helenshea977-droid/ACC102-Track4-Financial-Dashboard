# ACC102 Track4: AAPL Financial & Stock Price Visualization

## Project Overview
This interactive web application is developed as part of the ACC102 Track4 individual assignment. It provides a visual analysis of Apple Inc.'s financial performance and stock price trends from 2020 to 2024.

## Data Source
The data used in this project is obtained from the **WRDS (Wharton Research Data Services)** database, including:
- Annual financial statements (assets, sales, net income, shareholder equity)
- Daily stock prices

## Files in This Project
1.  `ACC102_Track4_Step1_Data_Acquisition.ipynb`
    - Connects to WRDS and extracts raw financial and stock price data via SQL queries.
    - Saves the results as CSV files.
2.  `ACC102_Track4_Step2_Data_Processing_and_Ratio_Calculation.ipynb`
    - Cleans and processes the raw data.
    - Calculates key financial ratios: **ROE, Profit Margin, and Asset Turnover**.
    - Merges financial data with annual average stock prices.
    - Exports the final dataset as `final_data.csv`.
3.  `streamlit_app.py`
    - The main Streamlit application file.
    - Reads `final_data.csv` and displays interactive tables and charts.

## How to Run the Application
1.  Ensure Python, Streamlit, Pandas, and Plotly are installed.
2.  Open the Anaconda Prompt.
3.  Navigate to the project directory:
    ```bash
    cd D:\year2\ACC102\Track4
4.  Run the Streamlit app: streamlit run streamlit_app.py
5.  The application will open in your default web browser at http://localhost:8501/

##Key Features
Interactive data table showing all financial and stock data.
Dynamic line charts for core financial metrics (Assets, Sales, Net Income, ROE).
Dual-axis chart comparing net income and stock price trends.
Clean and user-friendly interface.

## License
This project is for educational purposes only, as part of the ACC102 course requirements.