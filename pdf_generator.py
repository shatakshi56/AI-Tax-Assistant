from xhtml2pdf import pisa
from datetime import datetime
import os

def format_amount(amount):
    """Format amount with rupee symbol and proper formatting"""
    if amount is None:
        return "N/A"
    return f"₹{amount:,.2f}"

class PDFGenerator:
    @staticmethod
    def generate_tax_report(data, output_path):
        """Generate PDF report for tax calculation"""
        html_content = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; }}
                .header {{ text-align: center; margin-bottom: 20px; }}
                .section {{ margin: 20px 0; }}
                .table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
                .table th, .table td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                .table th {{ background-color: #f5f5f5; }}
                .highlight {{ color: #2c5282; font-weight: bold; }}
                .suggestions {{ background-color: #f8f9fa; padding: 15px; margin: 15px 0; border-radius: 5px; }}
                .footer {{ text-align: center; margin-top: 30px; font-size: 12px; color: #666; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Tax Calculation Report</h1>
                <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
        """

        if 'old_regime' in data and 'new_regime' in data:
            # Regime Comparison Report
            html_content += f"""
            <div class="section">
                <h2>Tax Regime Comparison</h2>
                <table class="table">
                    <tr>
                        <th>Component</th>
                        <th>Old Regime</th>
                        <th>New Regime</th>
                    </tr>
                    <tr>
                        <td>Annual Income</td>
                        <td>{format_amount(data['old_regime']['annual_income'])}</td>
                        <td>{format_amount(data['new_regime']['annual_income'])}</td>
                    </tr>
                    <tr>
                        <td>Total Deductions</td>
                        <td>{format_amount(data['old_regime']['total_deductions'])}</td>
                        <td>{format_amount(data['new_regime']['total_deductions'])}</td>
                    </tr>
                    <tr>
                        <td>Taxable Income</td>
                        <td>{format_amount(data['old_regime']['taxable_income'])}</td>
                        <td>{format_amount(data['new_regime']['taxable_income'])}</td>
                    </tr>
                    <tr>
                        <td>Base Tax</td>
                        <td>{format_amount(data['old_regime']['base_tax'])}</td>
                        <td>{format_amount(data['new_regime']['base_tax'])}</td>
                    </tr>
                    <tr>
                        <td>Surcharge</td>
                        <td>{format_amount(data['old_regime']['surcharge'])}</td>
                        <td>{format_amount(data['new_regime']['surcharge'])}</td>
                    </tr>
                    <tr>
                        <td>Health & Education Cess</td>
                        <td>{format_amount(data['old_regime']['cess'])}</td>
                        <td>{format_amount(data['new_regime']['cess'])}</td>
                    </tr>
                    <tr class="highlight">
                        <td><strong>Total Tax</strong></td>
                        <td><strong>{format_amount(data['old_regime']['total_tax'])}</strong></td>
                        <td><strong>{format_amount(data['new_regime']['total_tax'])}</strong></td>
                    </tr>
                </table>
            </div>

            <div class="section">
                <h2>Recommendation</h2>
                <div class="suggestions">
                    <p>The {data['recommended_regime'].upper()} regime is better for you.</p>
                    <p>Potential savings: {format_amount(data['potential_savings'])}</p>
                    <p>This represents a {data['comparison_details']['percentage_difference']:.2f}% difference in tax liability.</p>
                </div>
            </div>
            """

            # Add deductions breakdown for old regime
            if data['old_regime'].get('deductions_breakdown'):
                html_content += """
                <div class="section">
                    <h2>Deductions Breakdown (Old Regime)</h2>
                    <table class="table">
                        <tr>
                            <th>Deduction Type</th>
                            <th>Amount</th>
                            <th>Limit</th>
                        </tr>
                """
                
                for item in data['old_regime']['deductions_breakdown']['items']:
                    html_content += f"""
                        <tr>
                            <td>{item['name']}</td>
                            <td>{format_amount(item['amount'])}</td>
                            <td>{format_amount(item['limit']) if item['limit'] else 'No Limit'}</td>
                        </tr>
                    """

                html_content += f"""
                        <tr class="highlight">
                            <td colspan="2"><strong>Total Deductions</strong></td>
                            <td><strong>{format_amount(data['old_regime']['deductions_breakdown']['total'])}</strong></td>
                        </tr>
                    </table>
                </div>
                """

        else:
            # Single Regime Report
            regime_type = data.get('regime', 'old').upper()
            html_content += f"""
            <div class="section">
                <h2>{regime_type} Regime Tax Calculation</h2>
                <table class="table">
                    <tr>
                        <td>Annual Income</td>
                        <td>{format_amount(data['annual_income'])}</td>
                    </tr>
                    <tr>
                        <td>Total Deductions</td>
                        <td>{format_amount(data['total_deductions'])}</td>
                    </tr>
                    <tr>
                        <td>Taxable Income</td>
                        <td>{format_amount(data['taxable_income'])}</td>
                    </tr>
                    <tr>
                        <td>Base Tax</td>
                        <td>{format_amount(data['base_tax'])}</td>
                    </tr>
                    <tr>
                        <td>Surcharge</td>
                        <td>{format_amount(data['surcharge'])}</td>
                    </tr>
                    <tr>
                        <td>Health & Education Cess</td>
                        <td>{format_amount(data['cess'])}</td>
                    </tr>
                    <tr class="highlight">
                        <td><strong>Total Tax</strong></td>
                        <td><strong>{format_amount(data['total_tax'])}</strong></td>
                    </tr>
                </table>
            </div>
            """

            # Add deductions breakdown for old regime
            if regime_type == 'OLD' and data.get('deductions_breakdown'):
                html_content += """
                <div class="section">
                    <h2>Deductions Breakdown</h2>
                    <table class="table">
                        <tr>
                            <th>Deduction Type</th>
                            <th>Amount</th>
                            <th>Limit</th>
                        </tr>
                """
                
                for item in data['deductions_breakdown']['items']:
                    html_content += f"""
                        <tr>
                            <td>{item['name']}</td>
                            <td>{format_amount(item['amount'])}</td>
                            <td>{format_amount(item['limit']) if item['limit'] else 'No Limit'}</td>
                        </tr>
                    """

                html_content += f"""
                        <tr class="highlight">
                            <td colspan="2"><strong>Total Deductions</strong></td>
                            <td><strong>{format_amount(data['deductions_breakdown']['total'])}</strong></td>
                        </tr>
                    </table>
                </div>
                """

        # Add tax saving suggestions
        if data.get('tax_saving_suggestions'):
            html_content += """
            <div class="section">
                <h2>Tax Saving Suggestions</h2>
            """
            
            for suggestion in data['tax_saving_suggestions']:
                potential_saving = suggestion.get('potential_saving')
                saving_text = f"(Potential Saving: {format_amount(potential_saving)})" if potential_saving is not None else ""
                
                html_content += f"""
                <div class="suggestions">
                    <h3>{suggestion['type']} {saving_text}</h3>
                    <p>{suggestion['message']}</p>
                """
                
                if suggestion.get('details'):
                    html_content += "<ul>"
                    for detail in suggestion['details']:
                        html_content += f"<li>{detail}</li>"
                    html_content += "</ul>"
                
                html_content += "</div>"

        # Add footer
        html_content += """
            <div class="footer">
                <p>This is a computer-generated report. For any queries, please consult a tax professional.</p>
            </div>
        </body>
        </html>
        """

        # Ensure the reports directory exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        # Generate PDF
        with open(output_path, 'wb') as pdf_file:
            pisa.CreatePDF(html_content, dest=pdf_file)
