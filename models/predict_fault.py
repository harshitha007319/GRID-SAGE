
import joblib
import pandas as pd
from pathlib import Path


def predict_grid_conditions():

    project_folder = Path(__file__).resolve().parents[1]

    model_path = project_folder / "models" / "grid_fault_model.pkl"
    bus_file = project_folder / "data" / "processed" / "bus_results.csv"
    line_file = project_folder / "data" / "processed" / "line_results.csv"

    if not model_path.exists():
        print("Trained model not found. Train the model first.")
        return

    if not bus_file.exists() or not line_file.exists():
        print("Simulation results not found. Run grid_simulation.py first.")
        return

    model = joblib.load(model_path)

    buses = pd.read_csv(bus_file)
    lines = pd.read_csv(line_file)

    records = []

    # Predict bus voltage conditions
    for _, bus in buses.iterrows():

        prediction = model.predict(
            pd.DataFrame([{
                "voltage": bus["vm_pu"],
                "line_loading": 0.0
            }])
        )[0]

        records.append({
            "Component": bus["bus_name"],
            "Voltage (pu)": bus["vm_pu"],
            "Line Loading (%)": None,
            "AI Prediction": prediction
        })

    # Predict transmission line conditions
    for _, line in lines.iterrows():

        prediction = model.predict(
            pd.DataFrame([{
                "voltage": 1.0,
                "line_loading": line["loading_percent"]
            }])
        )[0]

        records.append({
            "Component": line["line_name"],
            "Voltage (pu)": None,
            "Line Loading (%)": line["loading_percent"],
            "AI Prediction": prediction
        })

    report = pd.DataFrame(records)

    output_file = (
        project_folder / "data" / "processed"
        / "ai_prediction_report.csv"
    )

    report.to_csv(output_file, index=False)

    print("\nGRID-SAGE AI PREDICTION REPORT")
    print("--------------------------------")
    print(report.to_string(index=False))

    print("\nAI prediction report saved successfully!")
    print(output_file)


if __name__ == "__main__":
    predict_grid_conditions()