import pandas as pd
import random

data = []

for _ in range(10000):

    income = random.randint(300000, 3000000)
    age = random.randint(22, 60)

    section_80c = random.randint(0, 150000)
    section_80d = random.randint(0, 25000)
    section_80ccd = random.randint(0, 50000)
    section_24 = random.randint(0, 200000)
    hra = random.randint(0, 200000)

    total_deductions = (
        section_80c +
        section_80d +
        section_80ccd +
        section_24 +
        hra
    )

    # TRUE LOGIC: calculate which regime is actually better

    taxable_old = income - total_deductions
    taxable_new = income

    def calc_old_tax(taxable):

        if taxable <= 250000:
            tax = 0
        elif taxable <= 500000:
            tax = (taxable - 250000) * 0.05
        elif taxable <= 1000000:
            tax = 12500 + (taxable - 500000) * 0.20
        else:
            tax = 112500 + (taxable - 1000000) * 0.30

        return tax * 1.04


    def calc_new_tax(taxable):

        if taxable <= 300000:
            tax = 0
        elif taxable <= 600000:
            tax = (taxable - 300000) * 0.05
        elif taxable <= 900000:
            tax = 15000 + (taxable - 600000) * 0.10
        elif taxable <= 1200000:
            tax = 45000 + (taxable - 900000) * 0.15
        elif taxable <= 1500000:
            tax = 90000 + (taxable - 1200000) * 0.20
        else:
            tax = 150000 + (taxable - 1500000) * 0.30

        return tax * 1.04


    old_tax = calc_old_tax(taxable_old)
    new_tax = calc_new_tax(taxable_new)

    regime = "old" if old_tax < new_tax else "new"

    data.append({

        "income": income,
        "age": age,
        "section_80c": section_80c,
        "section_80d": section_80d,
        "section_80ccd": section_80ccd,
        "section_24": section_24,
        "hra": hra,
        "regime": regime

    })

df = pd.DataFrame(data)

df.to_csv("tax_dataset.csv", index=False)

print("Dataset generated successfully")
