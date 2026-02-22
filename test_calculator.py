from tax_calculator import TaxCalculator

def test_tax_suggestions():
    # Test case 1: High income with some deductions
    income = 1500000
    deductions = {
        'section_80c': 100000,  # Some 80C investments
        'section_80d': 15000,   # Some health insurance
        'section_80ccd': 20000, # Some NPS investment
        'home_loan_interest': 150000  # Home loan interest
    }
    
    calculator = TaxCalculator(income, deductions)
    
    print("\n=== Test Case 1: High Income with Partial Deductions ===")
    print(f"Annual Income: Rs. {income:,.2f}")
    print("\nOld Regime Suggestions:")
    old_regime = calculator.calculate("old")
    for suggestion in old_regime['tax_saving_suggestions']:
        print(f"\n{suggestion['type']}:")
        print(f"Message: {suggestion['message'].replace('₹', 'Rs. ')}")
        print("Details:")
        for detail in suggestion['details']:
            print(f"- {detail.replace('₹', 'Rs. ')}")
        print(f"Potential Saving: Rs. {suggestion['potential_saving']:,.2f}")

    print("\nNew Regime Suggestions:")
    new_regime = calculator.calculate("new")
    for suggestion in new_regime['tax_saving_suggestions']:
        print(f"\n{suggestion['type']}:")
        print(f"Message: {suggestion['message'].replace('₹', 'Rs. ')}")
        print("Details:")
        for detail in suggestion['details']:
            print(f"- {detail.replace('₹', 'Rs. ')}")
        print(f"Potential Saving: Rs. {suggestion['potential_saving']:,.2f}")

    # Test case 2: Lower income with no deductions
    income = 700000
    deductions = {
        'section_80c': 0,
        'section_80d': 0,
        'section_80ccd': 0,
        'home_loan_interest': 0
    }
    
    calculator = TaxCalculator(income, deductions)
    
    print("\n\n=== Test Case 2: Lower Income with No Deductions ===")
    print(f"Annual Income: Rs. {income:,.2f}")
    print("\nOld Regime Suggestions:")
    old_regime = calculator.calculate("old")
    for suggestion in old_regime['tax_saving_suggestions']:
        print(f"\n{suggestion['type']}:")
        print(f"Message: {suggestion['message'].replace('₹', 'Rs. ')}")
        print("Details:")
        for detail in suggestion['details']:
            print(f"- {detail.replace('₹', 'Rs. ')}")
        print(f"Potential Saving: Rs. {suggestion['potential_saving']:,.2f}")

    print("\nNew Regime Suggestions:")
    new_regime = calculator.calculate("new")
    for suggestion in new_regime['tax_saving_suggestions']:
        print(f"\n{suggestion['type']}:")
        print(f"Message: {suggestion['message'].replace('₹', 'Rs. ')}")
        print("Details:")
        for detail in suggestion['details']:
            print(f"- {detail.replace('₹', 'Rs. ')}")
        print(f"Potential Saving: Rs. {suggestion['potential_saving']:,.2f}")

if __name__ == "__main__":
    test_tax_suggestions()
