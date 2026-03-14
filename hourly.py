import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import xgboost as xgb
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import matplotlib.pyplot as plt
from google.colab import drive
 


# Update this path to where your CSV is stored in your Drive
file_path = '/content/merged_hourly_cleaned.csv'

df = pd.read_csv(file_path)
df = df.sort_values('TIMESTAMP')

features = ['OPEN', 'HIGH', 'LOW', 'CLOSE', 'VOLUME']
X = df[features].values
y = df['CLOSE'].shift(-1).dropna().values
X = X[:-1]  # Align X to y

window = 10
X_lstm = np.array([X[i-window:i] for i in range(window, len(X))])
y_lstm = y[window-1:]

# Ensure equal lengths before splitting
min_len = min(len(X_lstm), len(y_lstm))
X_lstm, y_lstm = X_lstm[:min_len], y_lstm[:min_len]

X_train, X_test, y_train, y_test = train_test_split(
    X_lstm, y_lstm, test_size=0.2, shuffle=False
)
# Define and train LSTM model
model = Sequential([
    LSTM(50, input_shape=(window, len(features))),
    Dense(1)
])
model.compile(loss='mse', optimizer='adam')
model.fit(X_train, y_train, epochs=20, batch_size=32, verbose=2)

# Extract LSTM features
lstm_features_train = model.predict(X_train)
lstm_features_test = model.predict(X_test)

# Train XGBoost on LSTM features
xgb_reg = xgb.XGBRegressor(n_estimators=100)
xgb_reg.fit(lstm_features_train, y_train)

# Predict on test set
preds = xgb_reg.predict(lstm_features_test)

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, preds)
rmse = np.sqrt(mean_squared_error(y_test, preds))
r2 = r2_score(y_test, preds)

print(f"MAE: {mae:.4f}, RMSE: {rmse:.4f}, R2: {r2:.4f}")

# Create results DataFrame with accuracy column
results_df = pd.DataFrame({
    'True_Value': y_test,
    'Predicted_Value': preds,
})
# Accuracy as percentage closeness of prediction
results_df['Accuracy_Value'] = (1 - np.abs(results_df['Predicted_Value'] - results_df['True_Value']) / results_df['True_Value']) * 100

print(results_df.head())

# Save results with accuracy to CSV
results_df.to_csv('crypto_data/hourly_predictions_with_accuracy.csv', index=False)


plt.figure(figsize=(14, 7))
plt.plot(y_test[-100:], label='True Price', marker='o')
plt.plot(preds[-100:], label='Predicted Price', marker='x')
plt.title('Cryptocurrency Price Prediction - True vs Predicted')
plt.xlabel('Time steps (last 100)')
plt.ylabel('Price')
plt.legend()
plt.show()