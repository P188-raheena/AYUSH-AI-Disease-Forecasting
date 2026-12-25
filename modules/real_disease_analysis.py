import pandas as pd


def analyze_real_diseases(file_path="data/telangana_epiclim_processed.csv"):

    df = pd.read_csv(file_path)

    # Disease-wise analysis
    disease_summary = (
        df.groupby("Disease")
        .agg(
            Total_Reported_Cases=("Cases", "sum"),
            Average_Cases=("Cases", "mean"),
            Maximum_Cases=("Cases", "max"),
            Number_of_Reports=("Cases", "count"),
            Districts_Covered=("district", "nunique")
        )
        .reset_index()
    )

    disease_summary = disease_summary.sort_values(
        by="Total_Reported_Cases",
        ascending=False
    )

    # Year-wise disease analysis
    yearly_summary = (
        df.groupby(["year", "Disease"])
        .agg(
            Total_Reported_Cases=("Cases", "sum"),
            Number_of_Reports=("Cases", "count")
        )
        .reset_index()
    )

    # District-wise disease analysis
    district_summary = (
        df.groupby(["district", "Disease"])
        .agg(
            Total_Reported_Cases=("Cases", "sum"),
            Number_of_Reports=("Cases", "count")
        )
        .reset_index()
    )

    disease_summary.to_csv(
        "data/real_disease_summary.csv", index=False
    )

    yearly_summary.to_csv(
        "data/real_yearly_disease_summary.csv", index=False
    )

    district_summary.to_csv(
        "data/real_district_disease_summary.csv", index=False
    )

    print("\n========== DISEASE-WISE ANALYSIS ==========")
    print(disease_summary.to_string(index=False))

    print("\n========== ANALYSIS COMPLETED ==========")
    print("1. Disease summary created")
    print("2. Yearly disease summary created")
    print("3. District disease summary created")


if __name__ == "__main__":
    analyze_real_diseases()