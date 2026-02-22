# Tax Assistant

A web-based tax assistant that helps automate tax filing processes by simplifying calculations, identifying deductions, and minimizing errors with AI-powered predictions.

## Features

- Basic income tax calculation
- Deduction identification and calculation
- Tax saving suggestions
- AI-powered deduction predictions
- Tax regime recommendations
- PDF report generation
- User-friendly web interface

## Setup

1. Install Python 3.8 or higher
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python app.py
   ```
4. Open http://localhost:5000 in your browser

## Project Structure

- `app.py`: Main Flask application
- `tax_calculator.py`: Core tax calculation logic
- `ai_deduction_predictor.py`: AI-powered deduction prediction
- `ai_regime_predictor.py`: AI tax regime recommendations
- `pdf_generator.py`: PDF report generation
- `generate_tax_dataset.py`: Dataset generation for training
- `train_model.py`: Model training script
- `train_deduction_model.py`: Deduction model training
- `templates/`: HTML templates
- `static/`: CSS, JavaScript, and other static files
- `reports/`: Generated PDF reports
- `*.pkl`: Trained machine learning models

## AI Features

The application includes pre-trained machine learning models for:
- Intelligent deduction recommendations based on user profile
- Tax regime optimization suggestions
- Personalized tax saving strategies

## Dependencies

See `requirements.txt` for the complete list of dependencies including Flask, scikit-learn, pandas, and PDF generation libraries.
