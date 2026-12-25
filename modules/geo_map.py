
import folium
import pandas as pd


def create_disease_map(df):

    district_data = df.groupby("district").agg(
        total_cases=("cases", "sum"),
        latitude=("latitude", "mean"),
        longitude=("longitude", "mean")
    ).reset_index()

    # Demonstration risk classification
    q1 = district_data["total_cases"].quantile(0.33)
    q2 = district_data["total_cases"].quantile(0.66)

    def get_risk(cases):
        if cases <= q1:
            return "Low", "green"
        elif cases <= q2:
            return "Medium", "orange"
        return "High", "red"

    # Create map using OpenStreetMap
    disease_map = folium.Map(
        location=[
            district_data["latitude"].mean(),
            district_data["longitude"].mean()
        ],
        zoom_start=9,
        tiles="OpenStreetMap"
    )

    # Add district markers
    for _, row in district_data.iterrows():

        risk, color = get_risk(row["total_cases"])

        folium.CircleMarker(
            location=[
                row["latitude"],
                row["longitude"]
            ],
            radius=15,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.7,
            popup=folium.Popup(
                f"""
                <b>District:</b> {row['district']}<br>
                <b>Total Cases:</b> {row['total_cases']}<br>
                <b>Demonstration Risk:</b> {risk}
                """,
                max_width=300
            ),
            tooltip=row["district"]
        ).add_to(disease_map)

    # Add map legend
    legend = """
    <div style="
        position: fixed;
        bottom: 30px;
        left: 30px;
        width: 150px;
        background-color: white;
        border: 2px solid grey;
        z-index: 9999;
        padding: 10px;
        font-size: 14px;
        color: black;
    ">
    <b>Risk Levels</b><br>
    <span style="color:green;">●</span> Low<br>
    <span style="color:orange;">●</span> Medium<br>
    <span style="color:red;">●</span> High
    </div>
    """

    disease_map.get_root().html.add_child(
        folium.Element(legend)
    )

    return disease_map
