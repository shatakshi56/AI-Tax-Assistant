from ai_regime_predictor import AIRegimePredictor
from ai_deduction_predictor import AIDeductionPredictor


class TaxCalculator:
    def get_ai_tax_score(self):

        efficiency = (
            self.total_deductions /
            max(self.annual_income, 1)
        )

        score = int(efficiency * 100)

        return min(score, 100)
    
    def __init__(self, annual_income, deductions_data):

        self.annual_income = float(annual_income)

        self.deductions_data = self._sanitize_deductions(deductions_data)

        self.total_deductions = self._calculate_total_deductions()

        self.taxable_income_old = max(
            0,
            self.annual_income - self.total_deductions
        )

        self.taxable_income_new = self.annual_income

        self.ai_regime_predictor = AIRegimePredictor()

        self.ai_deduction_predictor = AIDeductionPredictor()


    # -------------------------
    # SANITIZE INPUT
    # -------------------------

    def _sanitize_deductions(self, deductions_data):

        sanitized = {}

        for key, value in deductions_data.items():

            try:
                sanitized[key] = float(value) if value else 0.0

            except:
                sanitized[key] = 0.0

        return sanitized


    def _calculate_total_deductions(self):

        return sum(self.deductions_data.values())


    # -------------------------
    # MAIN CALCULATE
    # -------------------------

    def calculate(self, regime="old"):

        if regime == "old":

            result = self._calculate_old_regime()

        else:

            result = self._calculate_new_regime()


        # AI regime recommendation
        ai_regime = self.ai_regime_predictor.predict(
            self.annual_income,
            30,
            self.deductions_data
        )

        result['ai_recommended_regime'] = ai_regime


        # AI deduction suggestion
        ai_deduction = self.get_ai_deduction_recommendations()

        if ai_deduction:

            result.setdefault(
                'tax_saving_suggestions',
                []
            ).append(ai_deduction)


        return result


    # -------------------------
    # OLD REGIME
    # -------------------------

    def _calculate_old_regime(self, for_comparison=False):

        taxable_income = self.taxable_income_old

        tax = 0

        if taxable_income <= 250000:

            tax = 0

        elif taxable_income <= 500000:

            tax = (taxable_income - 250000) * 0.05

        elif taxable_income <= 1000000:

            tax = 12500 + (taxable_income - 500000) * 0.20

        else:

            tax = 112500 + (taxable_income - 1000000) * 0.30


        surcharge = tax * 0.10 if taxable_income > 5000000 else 0

        cess = (tax + surcharge) * 0.04

        total_tax = tax + surcharge + cess


        result = {

            'regime': 'old',

            'annual_income': self.annual_income,

            'total_deductions': self.total_deductions,

            'taxable_income': taxable_income,

            'base_tax': tax,

            'surcharge': surcharge,

            'cess': cess,

            'total_tax': total_tax,

            'deductions': self.deductions_data,

            'deductions_breakdown': self.get_deductions_breakdown()

        }


        if not for_comparison:

            result['tax_saving_suggestions'] = []


        return result


    # -------------------------
    # NEW REGIME
    # -------------------------

    def _calculate_new_regime(self, for_comparison=False):

        taxable_income = self.taxable_income_new

        tax = 0

        if taxable_income <= 300000:

            tax = 0

        elif taxable_income <= 600000:

            tax = (taxable_income - 300000) * 0.05

        elif taxable_income <= 900000:

            tax = 15000 + (taxable_income - 600000) * 0.10

        elif taxable_income <= 1200000:

            tax = 45000 + (taxable_income - 900000) * 0.15

        elif taxable_income <= 1500000:

            tax = 90000 + (taxable_income - 1200000) * 0.20

        else:

            tax = 150000 + (taxable_income - 1500000) * 0.30


        surcharge = tax * 0.10 if taxable_income > 5000000 else 0

        cess = (tax + surcharge) * 0.04

        total_tax = tax + surcharge + cess


        result = {

            'regime': 'new',

            'annual_income': self.annual_income,

            'total_deductions': 0,

            'taxable_income': taxable_income,

            'base_tax': tax,

            'surcharge': surcharge,

            'cess': cess,

            'total_tax': total_tax

        }


        if not for_comparison:

            result['tax_saving_suggestions'] = []


        return result


    # -------------------------
    # COMPARE REGIMES
    # -------------------------

    def compare_regimes(self):

        old = self._calculate_old_regime(True)

        new = self._calculate_new_regime(True)

        old_tax = old['total_tax']

        new_tax = new['total_tax']

        recommended = 'old' if old_tax < new_tax else 'new'

        savings = abs(old_tax - new_tax)


        ai_regime = self.ai_regime_predictor.predict(

            self.annual_income,
            30,
            self.deductions_data

        )


        return {

            'old_regime': old,

            'new_regime': new,

            'recommended_regime': recommended,

            'ai_recommended_regime': ai_regime,

            'potential_savings': savings,

            'comparison_details': {

                'tax_difference': savings,

                'percentage_difference':

                (savings / max(old_tax, new_tax)) * 100

                if max(old_tax, new_tax) else 0

            }

        }


    # -------------------------
    # AI DEDUCTION RECOMMENDATION
    # -------------------------

    def get_ai_deduction_recommendations(self):

        prediction = self.ai_deduction_predictor.predict(

            self.annual_income,
            age=30

        )

        if not prediction:

            return None


        total = (

            prediction['section_80c'] +

            prediction['section_80d'] +

            prediction['section_80ccd']

        )


        return {

            "type": "AI Deduction Optimization",

            "message": "AI recommends optimal deductions.",

            "details": [

                f"80C: ₹{prediction['section_80c']:,}",

                f"80D: ₹{prediction['section_80d']:,}",

                f"NPS: ₹{prediction['section_80ccd']:,}"

            ],

            "potential_saving": int(total * 0.30)

        }


    # -------------------------
    # DEDUCTION BREAKDOWN
    # -------------------------

    def get_deductions_breakdown(self):

        return {

            'items': [

                {

                    'name': key,

                    'amount': value,

                    'limit': None

                }

                for key, value in self.deductions_data.items()

                if value > 0

            ],

            'total': self.total_deductions

        }
