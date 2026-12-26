from src.crop_info import get_crop_info
import numpy as np
import pandas as pd
import tensorflow as tf
import joblib

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "models" / "agrosmart_model.keras"
SCALER_PATH = BASE_DIR / "models" / "scaler.pkl"
ENCODER_PATH = BASE_DIR / "models" / "label_encoder.pkl"

# Load trained files
model = tf.keras.models.load_model(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
encoder = joblib.load(ENCODER_PATH)


def recommend_crop(N, P, K, temperature,
                   humidity, ph, rainfall):

    values = [
        N, P, K, temperature,
        humidity, ph, rainfall
    ]

    if not np.isfinite(values).all():
        raise ValueError("Enter valid numerical values.")

    if min(values) < 0:
        raise ValueError("Values cannot be negative.")

    # Prepare input
    input_data = pd.DataFrame(
        [values],
        columns=[
            "N", "P", "K",
            "temperature", "humidity",
            "ph", "rainfall"
        ]
    )

    # Scale input
    scaled_data = scaler.transform(input_data)

    # Predict probabilities
    predictions = model.predict(
        scaled_data, verbose=0
    )[0]

    # Get top 3 predictions
    top_indices = np.argsort(predictions)[-3:][::-1]

    results = []

    for index in top_indices:

        crop = encoder.inverse_transform([index])[0]

        confidence = predictions[index] * 100

        results.append({
            "crop": crop,
            "confidence": round(float(confidence), 2)
        })

    return results


if __name__ == "__main__":
    results = recommend_crop(
        N=90,
        P=42,
        K=43,
        temperature=20.8,
        humidity=82,
        ph=6.5,
        rainfall=202.9
    )

    for i, result in enumerate(results, 1):
        print(f"{i}. {result['crop']} - {result['confidence']:.2f}%")