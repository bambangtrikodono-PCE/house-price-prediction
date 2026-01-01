# 🏡 House Price Prediction AI (West Bandung)

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![PyQt6](https://img.shields.io/badge/GUI-PyQt6-green?logo=qt&logoColor=white)
![Data Science](https://img.shields.io/badge/Data-Scikit--Learn-orange?logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-grey)

A professional decision-support tool for property developers to estimate house prices in the West Bandung (Ngamprah) area. This application combines **Machine Learning** (Linear Regression), **Geospatial Analysis**, and **Financial Simulation** into a unified Desktop Dashboard.

---

## 🚀 Key Features

### 1. 🤖 AI-Powered Estimation
- Predicting selling prices based on **Land Area**, **Building Area**, and **Distance to Toll**.
- Built on a **Linear Regression** model trained on realistic market data (Cost-Plus Pricing Strategy).

### 2. 📊 Analytics Dashboard
- **Interactive Scatter Plots**: Visualize where your project sits compared to the market trend.
- Identify if a property is underpriced (Investment Opportunity) or overpriced.

### 3. 🏦 Financial & Mortgage Simulator
- **KPR Calculator**: Real-time estimation of monthly installments based on DP, Interest Rate, and Tenor.
- **Profit Analysis**: Automatic breakdown of Cost of Goods Sold (HPP) vs Estimated Profit.

### 4. 🗺️ Smart Location Picker
- Integrated **Interactive Map** (Leaflet via PyQtWebEngine).
- Automatically calculates the geodesic distance to **Padalarang Toll Gate**.

### 5. 📄 Professional Reporting
- One-click **PDF Export** for project proposals.
- Includes timestamps, property details, and financial breakdowns.

### 6. 💾 Data Persistence
- **History Tab**: Automatically saves every calculation to a local `SQLite` database.
- Never lose your project history.

---

## 🛠️ Tech Stack

-   **Language**: Python 3.12
-   **GUI Framework**: PyQt6 (Model-View-Controller Pattern)
-   **Web Engine**: PyQt6-WebEngine (for Maps)
-   **Data Science**: Scikit-Learn, Pandas, NumPy, Matplotlib
-   **Reporting**: ReportLab (PDF Generation)
-   **Geospatial**: Geopy
-   **Testing**: PyTest

---

## 📂 Project Structure

```text
project_root/
├── src/
│   ├── house_price/
│   │   ├── core/           # Core Business Logic (Model, Finance, Database)
│   │   ├── app/            # GUI Layer (Views, Controllers, Charts)
│   │   └── cli/            # Command Line Interface
├── assets/                 # Static Assets (Icons, HTML Maps)
├── tests/                  # Unit Test Suite
├── main.py                 # Application Entry Point
└── requirements.txt        # Dependencies
```

---

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/house-price-prediction.git
    cd house-price-prediction
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate   # Windows
    # source venv/bin/activate # Linux/Mac
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

---

## 🎮 Usage

### Running the Application
```bash
python main.py
```

### Running Tests
Ensure code reliability by running the test suite:
```bash
python -m pytest tests/
```

### Retraining the Model
To update the pricing coefficients based on new config assumptions:
```bash
python train_coefficients.py
```

---

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).
