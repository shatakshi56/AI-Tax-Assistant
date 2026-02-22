from flask import Flask, render_template, request, jsonify, send_file

from tax_calculator import TaxCalculator

from pdf_generator import PDFGenerator

from ai_deduction_predictor import AIDeductionPredictor



import os


app = Flask(__name__)

app.config['SECRET_KEY'] = 'your-secret-key-here'


# =====================================================
# HOME PAGE
# =====================================================

@app.route('/')
def index():

    return render_template('index.html')


# =====================================================
# TAX CALCULATION
# =====================================================

@app.route('/calculate', methods=['POST'])
def calculate_tax():

    try:

        data = request.get_json(force=True)

        if not data:
            return jsonify({
                "error": True,
                "message": "No input data received"
            }), 400

        annual_income = float(data.get('annual_income', 0) or 0)

        deductions_data = data.get('deductions', {}) or {}

        compare_regimes = bool(data.get('compare_regimes', False))


        calculator = TaxCalculator(
            annual_income,
            deductions_data
        )


        if compare_regimes:

            result = calculator.compare_regimes()

        else:

            regime = data.get('regime', 'old')

            result = calculator.calculate(regime)


        # ensure annual_income exists (IMPORTANT FIX)
        result['annual_income'] = annual_income

        return jsonify(result)


    except Exception as e:

        print("CALCULATE ERROR:", e)

        return jsonify({
            "error": True,
            "message": str(e)
        }), 400



# =====================================================
# AI AUTO DEDUCTION ROUTE
# =====================================================

@app.route('/ai_deductions', methods=['POST'])
def get_ai_deductions():

    try:

        data = request.get_json()

        income = float(data.get("income", 0))

        predictor = AIDeductionPredictor()

        prediction = predictor.predict(income, age=30)


        if not prediction:

            return jsonify({

                "error": "AI model not available"

            }), 400


        return jsonify({

            "section_80c": prediction["section_80c"],

            "section_80d": prediction["section_80d"],

            "section_80ccd": prediction["section_80ccd"]

        })


    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500





# =====================================================
# PDF GENERATION
# =====================================================

@app.route('/generate_pdf', methods=['POST'])
def generate_pdf():

    try:

        data = request.get_json(force=True)

        # ✅ ADD THESE LINES (THIS FIXES YOUR ERROR)

        if "annual_income" not in data:

            if "old_regime" in data:
                data["annual_income"] = data["old_regime"].get("annual_income", 0)

            elif "new_regime" in data:
                data["annual_income"] = data["new_regime"].get("annual_income", 0)

            else:
                data["annual_income"] = 0


        reports_dir = os.path.join(
            os.path.dirname(__file__),
            'reports'
        )

        os.makedirs(reports_dir, exist_ok=True)


        filename = f"tax_report_{data.get('timestamp', 'default')}.pdf"

        pdf_path = os.path.join(
            reports_dir,
            filename
        )


        PDFGenerator.generate_tax_report(
            data,
            pdf_path
        )


        return jsonify({
            "success": True,
            "filename": filename
        })


    except Exception as e:

        print("PDF ERROR:", e)

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500



# =====================================================
# DOWNLOAD PDF
# =====================================================

@app.route('/download_pdf/<filename>')
def download_pdf(filename):

    reports_dir = os.path.join(

        os.path.dirname(__file__),

        'reports'

    )

    return send_file(

        os.path.join(reports_dir, filename),

        mimetype='application/pdf',

        as_attachment=True,

        download_name=filename

    )


# =====================================================
# DEDUCTIONS INFO
# =====================================================

@app.route('/deductions')
def get_deductions():

    deductions = {

        'section_80c': {

            'name': 'Section 80C',

            'max_limit': 150000,

            'description': 'Investments and payments',

            'components': [

                'PPF',

                'ELSS',

                'Life Insurance',

                'EPF',

                'NPS',

                'Home Loan Principal',

                'Tuition Fees',

                'NSC',

                'Tax Saving FD'

            ]

        },

        'section_80d': {

            'name': 'Health Insurance',

            'max_limit': 25000,

            'description': 'Health insurance premium'

        },

        'section_80ccd': {

            'name': 'NPS',

            'max_limit': 50000,

            'description': 'National Pension Scheme'

        }

    }

    return jsonify(deductions)


# =====================================================
# RUN APP
# =====================================================

if __name__ == '__main__':

    app.run(debug=True)
