# ⚡ GRID-SAGE
### AI-Powered Smart Grid Digital Twin with Explainable Fault Prediction

## 📌 Project Overview

GRID-SAGE is an AI-powered Smart Grid Digital Twin designed to simulate electrical power systems, monitor grid conditions, detect abnormal operating conditions, and predict potential faults using Machine Learning.

The project combines Electrical Engineering concepts with Artificial Intelligence and Data Visualization to demonstrate how intelligent monitoring can support modern power system analysis.

It creates a virtual 5-bus power grid and analyzes voltage levels, line loading, and system conditions through an interactive dashboard.

## 🎯 Objectives

- Simulate a virtual electrical power grid.
- Monitor bus voltage levels.
- Analyze transmission line loading.
- Detect abnormal grid conditions.
- Predict power system faults using Machine Learning.
- Visualize grid performance through an interactive dashboard.
- Understand model predictions using feature importance.

## 🚀 Key Features

### 1. Power Grid Simulation
- Simulates a 5-bus electrical network.
- Performs power flow analysis.
- Generates bus voltage and line loading results.

### 2. Voltage Monitoring
- Monitors voltage levels across buses.
- Identifies under-voltage and over-voltage conditions.

### 3. Line Loading Analysis
- Monitors transmission line loading.
- Detects potential overload conditions.

### 4. Fault Detection
Identifies three abnormal conditions:
- Under Voltage
- Over Voltage
- Line Overload

### 5. AI-Based Fault Prediction
- Uses a Random Forest Classifier.
- Predicts grid operating conditions.
- Generates AI prediction reports.

### 6. Interactive Dashboard
Built using Streamlit, the dashboard provides:
- Grid overview
- Voltage monitoring
- Line monitoring
- Fault detection
- AI predictions
- Interactive simulation
- AI explainability

### 7. AI Explainability
Uses feature importance to show how voltage and line loading contribute to the model's predictions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing |
| NumPy | Numerical computing |
| Pandapower | Power system simulation |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Plotly | Interactive visualization |
| Streamlit | Web dashboard |
| Joblib | Model saving and loading |
| Git & GitHub | Version control |

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

**Input Features:**
- Voltage (pu)
- Line Loading (%)

**Output Classes:**
- NORMAL
- UNDER_VOLTAGE
- OVER_VOLTAGE
- OVERLOAD

The model is trained using a synthetic dataset generated for this project.

**Latest recorded test accuracy: 99.83%**

*Note: This accuracy is based on synthetic test data generated using predefined classification rules. It does not represent real-world grid prediction accuracy.*

## 📂 Project Structure

```text
GRID-SAGE/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── fault_classifier.py
│   ├── predict_fault.py
│   └── grid_fault_model.pkl
│
├── src/
│   ├── grid_simulation.py
│   ├── fault_detection.py
│   └── visualization.py
│
├── dashboard/
│   └── app.py
│
├── notebooks/
│
├── docs/
│
├── README.md
└── .gitignore
```

## ⚙️ Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/harshitha007319/GRID-SAGE.git
```

### Step 2: Open the Project Folder

```bash
cd GRID-SAGE
```

### Step 3: Create a Virtual Environment

```bash
py -3.12 -m venv .venv
```

### Step 4: Activate the Environment

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Packages

```bash
pip install numpy pandas scipy matplotlib plotly scikit-learn streamlit pandapower joblib
```

### Step 6: Run Grid Simulation

```bash
python src/grid_simulation.py
```

### Step 7: Run Fault Detection

```bash
python src/fault_detection.py
```

### Step 8: Train the Machine Learning Model

```bash
python models/fault_classifier.py
```

### Step 9: Run AI Fault Prediction

```bash
python models/predict_fault.py
```

### Step 10: Launch the Dashboard

```bash
streamlit run dashboard/app.py
```

Open the local dashboard at:

`http://localhost:8501`

## 📊 Project Outputs

The project generates:

- Bus voltage results
- Transmission line loading results
- Fault detection report
- Machine Learning training dataset
- Trained classification model
- AI prediction report
- Feature importance report and visualization

## 🔮 Future Improvements

- Integration with real-time power system data.
- Advanced fault classification techniques.
- Improved model validation using real-world datasets.
- Renewable energy integration simulation.
- Advanced grid visualization.
- Predictive maintenance analysis.

## ⚠️ Limitations

- The current system uses simulated power grid data.
- Machine Learning training data is synthetic.
- Predictions are intended for educational and demonstration purposes.
- The system is not connected to or designed to control a real electrical grid.

## 🎓 Application Domain

- Electrical and Electronics Engineering
- Smart Grid Technology
- Power System Analysis
- Artificial Intelligence
- Machine Learning
- Digital Twin Technology

## 👩‍💻 Developer

**Harshitha A G**

Engineering Student | Electrical and Electronics Engineering

## ⭐ Acknowledgement

This project demonstrates the integration of Electrical Engineering, Python programming, Machine Learning, and interactive visualization for smart grid analysis.

---

⭐ If you find this project interesting, consider giving the repository a star!
