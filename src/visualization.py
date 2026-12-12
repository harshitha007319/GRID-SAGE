
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def create_visualizations():

    # Locate project folders
    project_folder = Path(__file__).resolve().parents[1]
    data_folder = project_folder / "data" / "processed"

    bus_file = data_folder / "bus_results.csv"
    line_file = data_folder / "line_results.csv"

    # Check whether simulation results exist
    if not bus_file.exists() or not line_file.exists():
        print("Simulation CSV files not found. Run grid_simulation.py first.")
        return

    # Read simulation results
    bus_data = pd.read_csv(bus_file)
    line_data = pd.read_csv(line_file)

    # Create bus voltage graph
    plt.figure(figsize=(9, 5))
    plt.bar(bus_data["bus_name"], bus_data["vm_pu"])
    plt.axhline(y=1.0, linestyle="--", label="Reference Voltage")
    plt.title("GRID-SAGE: Bus Voltage Analysis")
    plt.xlabel("Bus")
    plt.ylabel("Voltage (per unit)")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(data_folder / "bus_voltage.png")
    plt.show()

    # Create transmission line loading graph
    plt.figure(figsize=(9, 5))
    plt.bar(line_data["line_name"], line_data["loading_percent"])
    plt.title("GRID-SAGE: Transmission Line Loading")
    plt.xlabel("Transmission Line")
    plt.ylabel("Loading (%)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(data_folder / "line_loading.png")
    plt.show()

    print("\nGRID-SAGE VISUALIZATION COMPLETED!")
    print("Graphs saved in data/processed/")


if __name__ == "__main__":
    create_visualizations()
