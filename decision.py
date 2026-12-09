
def evaluate_temperature(predicted_temp):

    if predicted_temp < 30:
        return "NORMAL: Greenhouse temperature is within the demonstration range."

    elif predicted_temp < 35:
        return "WARNING: Temperature is rising. Monitor greenhouse conditions."

    else:
        return "ALERT: High temperature detected. Cooling or ventilation is recommended."


# Test the decision system
test_temperature = 25.76

decision = evaluate_temperature(test_temperature)

print(decision)
