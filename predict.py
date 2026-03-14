#predict.py
import os
import pandas as pd
import numpy as np
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

def predict_crypto_nth_day(symbol: str, duration: str, nth_day: int):
    """
    Predict only the price of the nth day/hour for a crypto coin.

    Args:
        symbol (str): Cryptocurrency symbol, e.g., 'BTC', 'ETH'.
        duration (str): 'daily' or 'hourly'.
        nth_day (int): The day/hour to predict (1-based).

    Returns:
        float: Predicted price for the nth day/hour.
    """

    BASE_DIR = r"D:\mahak\university\Infosys_Internship\ML-Driven-Web-Platform-for-Cryptocurrency-Price-Forecasting_August_2025\Milestone-2"
    model_folder = os.path.join(BASE_DIR, "prediction_model")

    # Determine CSV and model paths
    if duration == "daily":
        data_folder = os.path.join(BASE_DIR, "Data", "DAILY")
        csv_file = os.path.join(data_folder, f"{symbol}-INR_daily.csv")
        model_file = os.path.join(model_folder, f"{symbol}-INR_daily_lstm.h5")

    elif duration == "hourly":
        data_folder = os.path.join(BASE_DIR, "Data", "HOURLY")
        csv_file = os.path.join(data_folder, f"{symbol}-INR_hourly.csv")
        model_file = os.path.join(model_folder, f"{symbol}-INR_hourly_lstm.h5")

    else:
        raise ValueError("Duration must be 'daily' or 'hourly'")

    # Check existence of files
    if not os.path.exists(csv_file):
        raise FileNotFoundError(f"No CSV data found at {csv_file}")
    if not os.path.exists(model_file):
        raise FileNotFoundError(f"No trained model found at {model_file}")

    # Load trained LSTM model
    model = load_model(model_file, compile=False)

    # Load and scale prices
    df = pd.read_csv(csv_file)
    if 'CLOSE' not in df.columns:
        raise ValueError("CSV file must contain a 'CLOSE' column")

    close_prices = df['CLOSE'].values.reshape(-1, 1)
    scaler = MinMaxScaler()
    scaled_prices = scaler.fit_transform(close_prices)

    # Prepare input sequence (last 60 prices)
    time_step = 60
    input_seq = scaled_prices[-time_step:].reshape(1, time_step, 1)

    # Forecast until nth day/hour
    for _ in range(nth_day):
        pred_scaled = model.predict(input_seq, verbose=0)
        new_point = pred_scaled.reshape(1, 1, 1)
        input_seq = np.append(input_seq[:, 1:, :], new_point, axis=1)

    # Return only the nth day/hour price
    pred_price = scaler.inverse_transform(pred_scaled)[0][0]
    return pred_price


def predict_crypto(symbol: str, duration: str, steps: int):
    """
    Predict multiple future prices (Day/Hour 1 to steps).

    Args:
        symbol (str): Cryptocurrency symbol, e.g., 'BTC', 'ETH'.
        duration (str): 'daily' or 'hourly'.
        steps (int): Forecast horizon.

    Returns:
        list: Predicted prices for 1..steps.
    """

    predictions = []
    for step in range(1, steps + 1):
        price = predict_crypto_nth_day(symbol, duration, step)
        predictions.append(price)
    return predictions
