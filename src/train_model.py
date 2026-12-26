
import pandas as pd
import numpy as np
import tensorflow as tf

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
import joblib

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "outputs" / "cleaned_crop_data.csv"
MODEL_DIR = BASE_DIR / "models"
OUTPUT_DIR = BASE_DIR / "outputs"

MODEL_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Reproducibility
np.random.seed(42)
tf.random.set_seed(42)


def train_model():

    print("Loading cleaned dataset...")

    df = pd.read_csv(DATA_PATH)

    # Input features
    X = df[
        [
            "N", "P", "K",
            "temperature", "humidity",
            "ph", "rainfall"
        ]
    ]

    # Target labels
    y = df["label"]

    # Encode crop names
    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.20,
        random_state=42,
        stratify=y_encoded
    )

    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))

    # Feature scaling
    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Build Deep Learning model
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(7,)),

        tf.keras.layers.Dense(
            128, activation="relu"
        ),

        tf.keras.layers.Dropout(0.2),

        tf.keras.layers.Dense(
            64, activation="relu"
        ),

        tf.keras.layers.Dropout(0.2),

        tf.keras.layers.Dense(
            32, activation="relu"
        ),

        tf.keras.layers.Dense(
            len(encoder.classes_),
            activation="softmax"
        )
    ])

    # Compile model
    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    print("\nDeep Learning model created!")
    model.summary()

    # Train model
    early_stop = tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=8,
        restore_best_weights=True
    )

    print("\nTraining started...")

    history = model.fit(
        X_train,
        y_train,
        epochs=60,
        batch_size=32,
        validation_split=0.15,
        callbacks=[early_stop],
        verbose=1
    )

    # Evaluate model
    print("\nEvaluating model...")

    predictions = model.predict(X_test)
    predicted_classes = np.argmax(predictions, axis=1)

    accuracy = accuracy_score(
        y_test,
        predicted_classes
    )

    print("\nMODEL PERFORMANCE")
    print("Accuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predicted_classes,
            target_names=encoder.classes_
        )
    )

    # Save model and preprocessing objects
    model.save(MODEL_DIR / "agrosmart_model.keras")

    joblib.dump(
        scaler,
        MODEL_DIR / "scaler.pkl"
    )

    joblib.dump(
        encoder,
        MODEL_DIR / "label_encoder.pkl"
    )

    # Save training history
    pd.DataFrame(history.history).to_csv(
        OUTPUT_DIR / "training_history.csv",
        index=False
    )

    # Save confusion matrix
    cm = confusion_matrix(
        y_test,
        predicted_classes
    )

    pd.DataFrame(
        cm,
        index=encoder.classes_,
        columns=encoder.classes_
    ).to_csv(OUTPUT_DIR / "confusion_matrix.csv")

    print("\nAll files saved successfully!")
    print("AgroSmart model training completed!")


if __name__ == "__main__":
    train_model()
