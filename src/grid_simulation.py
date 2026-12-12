
import pandapower as pp
from pathlib import Path


def create_grid():
    # Create an empty electrical network
    net = pp.create_empty_network(name="GRID-SAGE")

    # Create 5 buses with 20 kV voltage level
    buses = []

    for i in range(5):
        bus = pp.create_bus(
            net,
            vn_kv=20,
            name=f"Bus {i + 1}"
        )
        buses.append(bus)

    # Connect external power supply to Bus 1
    pp.create_ext_grid(
        net,
        bus=buses[0],
        vm_pu=1.02,
        name="Main Grid"
    )

    # Create transmission lines
    line_connections = [
        (0, 1, 2.0),
        (1, 2, 3.0),
        (1, 3, 2.5),
        (3, 4, 2.0)
    ]

    for start, end, length in line_connections:
        pp.create_line_from_parameters(
            net,
            from_bus=buses[start],
            to_bus=buses[end],
            length_km=length,
            r_ohm_per_km=0.164,
            x_ohm_per_km=0.08,
            c_nf_per_km=210,
            max_i_ka=0.4,
            name=f"Line {start + 1}-{end + 1}"
        )

    # Add loads to the network
    pp.create_load(
        net, bus=buses[2],
        p_mw=1.5, q_mvar=0.4,
        name="Load 1"
    )

    pp.create_load(
        net, bus=buses[3],
        p_mw=1.0, q_mvar=0.3,
        name="Load 2"
    )

    pp.create_load(
        net, bus=buses[4],
        p_mw=0.8, q_mvar=0.2,
        name="Load 3"
    )

    return net


def run_simulation():
    print("\nStarting GRID-SAGE simulation...")

    net = create_grid()

    # Run power flow analysis
    try:
        pp.runpp(net, algorithm="nr")

        if not net.converged:
            print("Power flow did not converge.")
            return

    except Exception as error:
        print("Simulation error:", error)
        return

    # Prepare bus voltage results
    bus_results = net.res_bus.copy()
    bus_results["bus_name"] = net.bus["name"].values
    bus_results.insert(
        0, "bus_id",
        bus_results.index
    )

    # Prepare transmission line results
    line_results = net.res_line.copy()
    line_results["line_name"] = net.line["name"].values
    line_results.insert(
        0, "line_id",
        line_results.index
    )

    # Find project directory
    project_folder = Path(__file__).resolve().parents[1]

    # Create output directory
    output_folder = project_folder / "data" / "processed"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Save results
    bus_results.to_csv(
        output_folder / "bus_results.csv",
        index=False
    )

    line_results.to_csv(
        output_folder / "line_results.csv",
        index=False
    )

    # Display results
    print("\nGRID-SAGE SIMULATION COMPLETED!")
    print("\nBUS VOLTAGE RESULTS:")

    print(
        bus_results[
            ["bus_name", "vm_pu", "va_degree"]
        ].to_string(index=False)
    )

    print("\nTRANSMISSION LINE RESULTS:")

    print(
        line_results[
            ["line_name", "loading_percent"]
        ].to_string(index=False)
    )

    print("\nCSV files saved successfully!")
    print("Location: data/processed/")


if __name__ == "__main__":
    run_simulation()
