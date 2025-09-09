from prophet import Prophet
import matplotlib.pyplot as plt

def forecast_sales(df):
    data = df.rename(columns={"Date":"ds", "Sales":"y"})
    model = Prophet()
    model.fit(data)

    future = model.make_future_dataframe(periods=180)  # next 6 months
    forecast = model.predict(future)

    model.plot(forecast)
    plt.title("Sales Forecast")
    plt.show()
