document.addEventListener('DOMContentLoaded', function () {

    const taxForm = document.getElementById('taxForm');
    const compareRegimesCheckbox = document.getElementById('compareRegimes');
    const incomeInput = document.getElementById('annual_income');

    compareRegimesCheckbox.addEventListener('change', function () {
        const radios = document.querySelectorAll('input[name="regime"]');
        radios.forEach(r => r.disabled = this.checked);
    });

    taxForm.addEventListener('submit', function (e) {
        e.preventDefault();
        calculateTax();
    });

    document.querySelectorAll('.deduction-input').forEach(input => {
        input.addEventListener('input', function () {
            const max = this.dataset.max;
            if (max && parseFloat(this.value) > parseFloat(max)) {
                this.value = max;
            }
        });
    });

    incomeInput.addEventListener('blur', autofillAIDeductions);

});


/* ================================
   AI AUTOFILL
================================ */

function autofillAIDeductions() {

    const income = document.getElementById("annual_income").value;
    if (!income || income <= 0) return;

    fetch("/ai_deductions", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ income })
    })
    .then(res => res.json())
    .then(data => {

        if (data.error) return;

        if (data.section_80c !== undefined)
            document.querySelector('[name="section_80c"]').value = data.section_80c;

        if (data.section_80d !== undefined)
            document.querySelector('[name="section_80d"]').value = data.section_80d;

        if (data.section_80ccd !== undefined)
            document.querySelector('[name="section_80ccd"]').value = data.section_80ccd;

        showSingleMessage("🤖 AI suggested deductions applied");

    });

}


/* ================================
   COLLECT DEDUCTIONS
================================ */

function collectDeductions() {

    const deductions = {};

    document.querySelectorAll('.deduction-input').forEach(input => {
        if (input.value && parseFloat(input.value) > 0) {
            deductions[input.name] = parseFloat(input.value);
        }
    });

    return deductions;
}


/* ================================
   CALCULATE TAX
================================ */

function calculateTax() {

    const income = document.getElementById('annual_income').value;

    if (!income || income <= 0) {
        alert("Enter valid income");
        return;
    }

    const deductions = collectDeductions();
    const compare = document.getElementById('compareRegimes').checked;
    const regime = document.querySelector('input[name="regime"]:checked').value;

    fetch("/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            annual_income: income,
            deductions: deductions,
            regime: regime,
            compare_regimes: compare
        })
    })
    .then(res => res.json())
    .then(data => {

        if (data.error) {
            alert(data.message);
            return;
        }

        updateResults(data);
        generatePDFReport(data);

    });

}


/* ================================
   UPDATE RESULTS (CLEAN VERSION)
================================ */

function updateResults(data) {

    const resultCard = document.getElementById('resultCard');
    const suggestions = document.getElementById("suggestions");

    // Clear old suggestions + messages
    suggestions.innerHTML = "";

    resultCard.classList.remove('d-none');

    let income = 0;
    let tax = 0;

    const recommended = data.recommended_regime;

    if (data.old_regime && data.new_regime) {

        if (recommended === "old") {
            income = data.old_regime.annual_income;
            tax = data.old_regime.total_tax;
        } else {
            income = data.new_regime.annual_income;
            tax = data.new_regime.total_tax;
        }

    } else {

        income = data.annual_income;
        tax = data.total_tax;

    }

    document.getElementById("annual_income_result")
        .textContent = `₹${Number(income).toLocaleString("en-IN")}`;

    document.getElementById("total_tax_result")
        .textContent = `₹${Number(tax).toLocaleString("en-IN")}`;

    // Recommendation Bar (NO BLANK BAR)
    let text = `Recommended Regime: ${recommended.toUpperCase()}`;

    if (data.ai_recommended_regime) {
        text += ` | AI Prediction: ${data.ai_recommended_regime.toUpperCase()}`;
    }

    document.getElementById("regime_recommendation").textContent = text;

    if (data.tax_saving_suggestions) {
        showTaxSavingSuggestions(data.tax_saving_suggestions);
    }

}


/* ================================
   SUGGESTIONS
================================ */

function showTaxSavingSuggestions(suggestions) {

    const container = document.getElementById("suggestions");

    const title = document.createElement("h5");
    title.innerText = "Tax Saving Suggestions";
    container.appendChild(title);

    suggestions.forEach(s => {

        const card = document.createElement("div");
        card.className = "card mb-2";

        card.innerHTML = `
            <div class="card-body">
                <h6>${s.type}</h6>
                <p>${s.message}</p>
                <p><b>Saving:</b> ₹${Math.round(s.potential_saving).toLocaleString("en-IN")}</p>
            </div>
        `;

        container.appendChild(card);
    });

}


/* ================================
   PDF
================================ */

function generatePDFReport(data) {

    fetch("/generate_pdf", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            ...data,
            timestamp: Date.now()
        })
    })
    .then(res => res.json())
    .then(result => {

        if (!result.success) return;

        const link = document.createElement("a");
        link.href = `/download_pdf/${result.filename}`;
        link.textContent = "Download Tax Report";
        link.className = "btn btn-success mt-3";
        link.target = "_blank";

        document.getElementById("suggestions").appendChild(link);

    });

}


/* ================================
   SINGLE MESSAGE (NO DUPLICATES)
================================ */

function showSingleMessage(msg) {

    const container = document.getElementById("suggestions");

    container.innerHTML = `
        <div class="alert alert-success">${msg}</div>
    `;
}