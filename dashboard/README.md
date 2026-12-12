# ⚡ GRID-SAGE
### AI-Powered Smart Grid Digital Twin with Explainable Fault Prediction

## 📌 Project Overview

GRID-SAGE is a Python-based smart grid simulation and monitoring project that combines electrical power system simulation, machine learning, fault detection and interactive visualization.

The project simulates a five-bus electrical network and uses a Random Forest classification model to identify abnormal grid operating conditions.

## 🎯 Objectives

- Simulate an electrical power grid.
- Monitor bus voltage levels.
- Analyze transmission line loading.
- Detect abnormal electrical conditions.
- Predict grid conditions using machine learning.
- Explain model feature importance.
- Visualize results through an interactive dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- SciPy
- Pandapower
- Scikit-learn
- Matplotlib
- Plotly
- Streamlit

## ⚙️ Key Features

### 1. Grid Simulation
Simulates a five-bus electrical network using Pandapower.

### 2. Voltage Monitoring
Analyzes voltage levels at different buses.

### 3. Line Loading Analysis
Monitors transmission line loading percentages.

### 4. Fault Detection
Identifies:
- Normal conditions
- Under-voltage
- Over-voltage
- Line overload

### 5. AI Fault Prediction
Uses a Random Forest classifier to predict abnormal operating conditions.

### 6. Interactive Fault Simulation
Allows users to change simulated voltage and line loading values and observe model predictions.

### 7. AI Explainability
Displays feature importance to show how the model uses voltage and line loading information.

## 🧠 Machine Learning Model

Algorithm: Random Forest Classifier

Input Features:
- Voltage (pu)
- Line Loading (%)

Output Classes:
- NORMAL
- UNDER_VOLTAGE
- OVER_VOLTAGE
- OVERLOAD

The model is trained and evaluated using synthetically generated data.

## 📊 Model Performance

The latest training run achieved approximately 99.83% accuracy on its synthetic test dataset.

This result does not represent verified performance on real electrical-grid data.

## 📁 Project Structure

```text
GRID-SAGE/
│
├── dashboard/
│   └── app.py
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
│   ├── visualization.py
│   └── fault_detection.py
│
├── notebooks/
├── docs/
└── README.md
```

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd GRID-SAGE
```

### 3. Create a Virtual Environment

```bash
py -3.12 -m venv .venv
```

### 4. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install numpy pandas scipy matplotlib plotly scikit-learn streamlit pandapower joblib
```

### 6. Run Grid Simulation

```bash
python src/grid_simulation.py
```

### 7. Run Fault Detection

```bash
python src/fault_detection.py
```

### 8. Train the AI Model

```bash
python models/fault_classifier.py
```

### 9. Generate AI Predictions

```bash
python models/predict_fault.py
```

### 10. Launch Dashboard

```bash
streamlit run dashboard/app.py
```

Open:

`http://localhost:8501`

## 🔬 Project Limitations

- The project uses simulated electrical network data.
- The machine learning training dataset is synthetically generated.
- Predictions have not been validated against real grid measurements.
- The dashboard is not connected to a live electrical power system.

## 🚀 Future Improvements

- Integration of real electrical grid datasets.
- Advanced fault classification.
- Improved model explainability.
- Real-time monitoring using suitable data sources.
- Enhanced dashboard analytics.

## 👩‍💻 Project Domain

Electrical and Electronics Engineering | Artificial Intelligence | Power Systems | Machine Learning

---

**GRID-SAGE — Making Smart Grid Monitoring Intelligent.**