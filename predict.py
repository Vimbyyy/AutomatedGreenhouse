
import joblib
import pandas as pd

# Load the trained greenhouse model
model = joblib.load("greenhouse_model.pkl")


def predict_temperature(tin1, tout, hin1, irr, wv):

    # Arrange input measurements in the same format used during training
    input_data = pd.DataFrame([{
        "Tin1": tin1,
        "Tout": tout,
        "Hin1": hin1,
        "Irr": irr,
        "Wv": wv
    }])

    # Predict temperature 10 minutes ahead
    prediction = model.predict(input_data)

    return prediction[0]


# Test the prediction function
future_temperature = predict_temperature(
    tin1=28.0,
    tout=24.0,
    hin1=55.0,
    irr=0.5,
    wv=1.2
)

print(f"Predicted temperature in 10 minutes: {future_temperature:.2f} °C")

