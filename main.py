
import pandas as pd
from src.data_preprocessing import load_data, preprocess_data
from src.eda import perform_eda
from src.forecasting import forecast_sales

def main():
    # Load & preprocess data
    df = load_data("data/sales_data.csv")
    df = preprocess_data(df)

    # Perform EDA
    perform_eda(df)

    # Forecast future sales
    forecast_sales(df)

if __name__ == "__main__":
    main()
