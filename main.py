
from predict import predict_temperature
from decision import evaluate_temperature

# Example greenhouse readings
current_temperature = 28.0
outside_temperature = 24.0
humidity = 55.0
irrigation = 0.5
wind = 1.2

# Predict temperature
predicted_temp = predict_temperature(
    current_temperature,
    outside_temperature,
    humidity,
    irrigation,
    wind
)

# Evaluate prediction
recommendation = evaluate_temperature(predicted_temp)

# Display results
print("GREENHOUSE MANAGEMENT SYSTEM")
print(f"Current temperature: {current_temperature} °C")
print(f"Predicted temperature in 10 minutes: {predicted_temp:.2f} °C")
print(f"System recommendation: {recommendation}")
