import pandas as pd
from sklearn.ensemble import IsolationForest

from modules.preprocessing import load_and_clean_data


def detect_anomalies():

    df = load_and_clean_data()

    results = []

    for (district, disease), group in df.groupby(
        ["district", "disease"]
    ):

        group = group.copy()

        model = IsolationForest(
            contamination=0.10,
            random_state=42
        )

        group["anomaly"] = model.fit_predict(
            group[["cases"]]
        )

        group["status"] = group["anomaly"].map({
            1: "Normal",
            -1: "Anomaly Detected"
        })

        results.append(group)

    final_df = pd.concat(results, ignore_index=True)

    return final_df


if __name__ == "__main__":

    results = detect_anomalies()

    print("\n========== ANOMALY DETECTION ==========")

    print("\nAnomaly Summary:")

    print(results["status"].value_counts())

    print("\nDetected Anomalies:")

    anomalies = results[
        results["status"] == "Anomaly Detected"
    ]

    print(
        anomalies[
            ["date", "district", "disease", "cases", "status"]
        ].to_string(index=False)
    )