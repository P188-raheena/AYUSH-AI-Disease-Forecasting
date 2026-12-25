import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from modules.preprocessing import load_and_clean_data


def predict_regional_risk():

    df = load_and_clean_data()

    # Create demonstration risk labels
    low = df["cases"].quantile(0.33)
    high = df["cases"].quantile(0.66)

    def classify_risk(cases):
        if cases <= low:
            return "Low Risk"
        elif cases <= high:
            return "Medium Risk"
        else:
            return "High Risk"

    df["risk"] = df["cases"].apply(classify_risk)

    # Select features
    features = [
        "cases",
        "rainfall",
        "temperature",
        "month",
        "latitude",
        "longitude"
    ]

    X = df[features]
    y = df["risk"]

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Train Random Forest
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Evaluate model
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    # Predict regional risk
    df["predicted_risk"] = model.predict(X)

    result = df[
        [
            "district",
            "disease",
            "date",
            "cases",
            "predicted_risk"
        ]
    ]

    return result, accuracy, model


if __name__ == "__main__":

    results, accuracy, model = predict_regional_risk()

    print("\n========== REGIONAL RISK PREDICTION ==========")

    print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

    print("\nRisk Distribution:")
    print(results["predicted_risk"].value_counts())

    print("\nPrediction Results:")
    print(results.tail(15).to_string(index=False))