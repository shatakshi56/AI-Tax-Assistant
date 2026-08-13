# 🧾 AI Tax Assistant

> An intelligent, web-based Indian income tax assistant powered by machine learning — simplifying deduction identification, regime comparison, and tax report generation.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🧮 **Tax Calculation** | Accurate income tax computation for both Old and New tax regimes (FY 2023-24) |
| ⚖️ **Regime Comparison** | Side-by-side comparison of Old vs New regime with savings breakdown |
| 🤖 **AI Regime Recommendation** | ML model predicts the most beneficial tax regime based on your income & deductions |
| 💡 **AI Deduction Suggestions** | Recommends optimal Section 80C, 80D, and 80CCD(1B) deductions using a trained model |
| 📄 **PDF Report Generation** | Download a detailed tax report as a professional PDF |
| 🌐 **Web Interface** | Clean, user-friendly Flask-based web UI |

---

## 🗂️ Project Structure

```
tax-assistant/
│
├── app.py                    # Main Flask application & API routes
├── tax_calculator.py         # Core tax calculation logic (Old & New regimes)
├── ai_deduction_predictor.py # ML model for deduction recommendations
├── ai_regime_predictor.py    # ML model for tax regime recommendations
├── pdf_generator.py          # PDF tax report generation (ReportLab/xhtml2pdf)
│
├── train_model.py            # Training script for the regime predictor
├── train_deduction_model.py  # Training script for the deduction predictor
├── generate_tax_dataset.py   # Synthetic dataset generation for training
│
├── tax_ai_model.pkl          # Pre-trained regime recommendation model
├── deduction_ai_model.pkl    # Pre-trained deduction optimization model
├── tax_dataset.csv           # Training data for regime model
├── deduction_dataset.csv     # Training data for deduction model
│
├── templates/
│   └── index.html            # Main web application UI
├── static/                   # CSS, JavaScript, and other static assets
├── reports/                  # Auto-generated PDF tax reports (runtime)
│
├── requirements.txt          # Python dependencies
└── test_calculator.py        # Unit tests for tax calculations
```

---

## 🚀 Setup & Installation

### Prerequisites

- Python **3.8** or higher
- pip

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/shatakshi56/AI-Tax-Assistant.git
   cd AI-Tax-Assistant
   ```

2. **Create a virtual environment** *(recommended)*
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in your browser**
   ```
   http://localhost:5000
   ```

---

## 🤖 AI Models

The application ships with two **pre-trained scikit-learn models**:

### `tax_ai_model.pkl` — Regime Predictor
- **Input features:** `income`, `age`, `section_80c`, `section_80d`, `section_80ccd`, `section_24`, `hra`
- **Output:** `"old"` or `"new"` (recommended tax regime)

### `deduction_ai_model.pkl` — Deduction Optimizer
- **Input features:** `income`, `age`
- **Output:** Optimal amounts for `section_80c`, `section_80d`, `section_80ccd`

### Retraining the Models *(optional)*

```bash
# Generate a fresh synthetic dataset
python generate_tax_dataset.py

# Retrain the regime recommendation model
python train_model.py

# Retrain the deduction optimization model
python train_deduction_model.py
```

---

## 🧮 Tax Regime Details

### Old Regime (with deductions)

| Taxable Income | Tax Rate |
|---|---|
| Up to ₹2,50,000 | Nil |
| ₹2,50,001 – ₹5,00,000 | 5% |
| ₹5,00,001 – ₹10,00,000 | 20% |
| Above ₹10,00,000 | 30% |

### New Regime (FY 2023-24)

| Taxable Income | Tax Rate |
|---|---|
| Up to ₹3,00,000 | Nil |
| ₹3,00,001 – ₹6,00,000 | 5% |
| ₹6,00,001 – ₹9,00,000 | 10% |
| ₹9,00,001 – ₹12,00,000 | 15% |
| ₹12,00,001 – ₹15,00,000 | 20% |
| Above ₹15,00,000 | 30% |

> **Note:** A 10% surcharge applies for income above ₹50 lakh, and a 4% Health & Education Cess applies on total tax.

---

## 📋 Supported Deductions (Old Regime)

| Section | Description | Maximum Limit |
|---|---|---|
| **80C** | PPF, ELSS, LIC, EPF, NPS, Home Loan Principal, Tuition Fees, NSC, Tax-Saving FD | ₹1,50,000 |
| **80D** | Health Insurance Premium | ₹25,000 |
| **80CCD(1B)** | National Pension Scheme (additional) | ₹50,000 |
| **Section 24** | Home Loan Interest | As applicable |
| **HRA** | House Rent Allowance | As applicable |

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serve the main web UI |
| `POST` | `/calculate` | Calculate tax for a given income and deductions |
| `POST` | `/ai_deductions` | Get AI-powered deduction suggestions |
| `GET` | `/deductions` | Fetch available deduction categories |
| `POST` | `/generate_pdf` | Generate a PDF tax report |
| `GET` | `/download_pdf/<filename>` | Download a generated PDF report |

### Example: `/calculate` Request

```json
{
  "annual_income": 1200000,
  "regime": "old",
  "compare_regimes": true,
  "deductions": {
    "section_80c": 150000,
    "section_80d": 25000,
    "section_80ccd": 50000,
    "hra": 120000
  }
}
```

---

## 🧪 Running Tests

```bash
python test_calculator.py
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, Flask 3.0 |
| **ML / AI** | scikit-learn, pandas, NumPy, joblib |
| **PDF Generation** | ReportLab, xhtml2pdf |
| **Frontend** | HTML, CSS, JavaScript |
| **Forms** | Flask-WTF, WTForms |

---

## 📄 License

This project is open source. Feel free to use, modify, and distribute it.
