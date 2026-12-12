
import pandas as pd
from pathlib import Path


def detect_faults():

    # Locate project directory
    project_folder = Path(__file__).resolve().parents[1]
    data_folder = project_folder / "data" / "processed"

    bus_file = data_folder / "bus_results.csv"
    line_file = data_folder / "line_results.csv"

    # Check input files
    if not bus_file.exists() or not line_file.exists():
        print("Simulation results not found. Run grid_simulation.py first.")
        return

    # Read simulation results
    bus_data = pd.read_csv(bus_file)
    line_data = pd.read_csv(line_file)

    fault_records = []

    # Check bus voltage conditions
    for _, bus in bus_data.iterrows():

        voltage = bus["vm_pu"]
        bus_name = bus["bus_name"]

        if voltage < 0.95:
            status = "UNDER-VOLTAGE"

        elif voltage > 1.05:
            status = "OVER-VOLTAGE"

        else:
            status = "NORMAL"

        fault_records.append({
            "Component": bus_name,
            "Measured Value": voltage,
            "Unit": "pu",
            "Condition": status
        })

    # Check transmission line loading
    for _, line in line_data.iterrows():

        loading = line["loading_percent"]
        line_name = line["line_name"]

        if loading > 100:
            status = "OVERLOAD"

        else:
            status = "NORMAL"

        fault_records.append({
            "Component": line_name,
            "Measured Value": loading,
            "Unit": "%",
            "Condition": status
        })

    # Create fault report
    report = pd.DataFrame(fault_records)

    report_file = data_folder / "fault_report.csv"
    report.to_csv(report_file, index=False)

    print("\nGRID-SAGE FAULT DETECTION REPORT")
    print("--------------------------------")

    print(report.to_string(index=False))

    abnormal = report[report["Condition"] != "NORMAL"]

    print("\nSUMMARY")

    if abnormal.empty:
        print("No abnormal conditions detected in this simulation.")
    else:
        print("Abnormal conditions detected:")
        print(abnormal.to_string(index=False))

    print("\nFault report saved successfully!")
    print("Location: data/processed/fault_report.csv")


if __name__ == "__main__":
    detect_faults()
