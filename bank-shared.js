/**
 * ══════════════════════════════════════════════
 * FEDERATED BANKING SYSTEM — Shared Bank Logic
 * Handles login, search, eligibility checks
 * ══════════════════════════════════════════════
 */

const API_URL = 'http://localhost:5000/api';
let currentCustomer = null;

// ── Login ──
function handleLogin(event) {
    event.preventDefault();
    const u = document.getElementById('username').value;
    const p = document.getElementById('password').value;
    if (u && p) {
        document.getElementById('loginPage').style.display = 'none';
        document.getElementById('dashboard').classList.add('active');
        document.getElementById('username').value = '';
        document.getElementById('password').value = '';
    } else {
        const err = document.getElementById('errorMsg');
        err.textContent = 'Please enter valid credentials';
        err.style.display = 'block';
        setTimeout(() => err.style.display = 'none', 3000);
    }
}

// ── Logout ──
function logout() {
    document.getElementById('dashboard').classList.remove('active');
    document.getElementById('loginPage').style.display = 'flex';
    currentCustomer = null;
    // Reset UI
    document.getElementById('customerInfo').classList.remove('active');
    document.getElementById('notFound').classList.remove('active');
    document.getElementById('checkEligibilityBtn').classList.remove('active');
    document.getElementById('eligibilityResults').classList.remove('active');
}

// ── Search Customer ──
function searchCustomer() {
    const name = document.getElementById('customerName').value.trim().toLowerCase();
    const customerInfoDiv = document.getElementById('customerInfo');
    const notFoundDiv = document.getElementById('notFound');
    const checkBtn = document.getElementById('checkEligibilityBtn');
    const resultsDiv = document.getElementById('eligibilityResults');

    if (!name) {
        customerInfoDiv.classList.remove('active');
        notFoundDiv.classList.remove('active');
        checkBtn.classList.remove('active');
        return;
    }

    // bankCustomers is defined in each bank's HTML
    const customer = bankCustomers.find(c => c.name.toLowerCase().includes(name));

    if (customer) {
        currentCustomer = customer;
        displayCustomerInfo(customer, customerInfoDiv);
        customerInfoDiv.classList.add('active');
        notFoundDiv.classList.remove('active');
        checkBtn.classList.add('active');
        resultsDiv.classList.remove('active');
    } else {
        customerInfoDiv.classList.remove('active');
        notFoundDiv.classList.add('active');
        checkBtn.classList.remove('active');
        resultsDiv.classList.remove('active');
    }
}

// ── Display Customer Info ──
function displayCustomerInfo(customer, container) {
    const edu = ['', 'Graduate', 'University', 'High School', 'Other'];
    const mar = ['Single', 'Married', 'Other'];
    container.innerHTML = `
        <h3><span class="icon">👤</span> Customer Profile</h3>
        <div class="info-grid">
            <div class="info-item"><div class="info-label">Full Name</div><div class="info-value">${customer.name}</div></div>
            <div class="info-item"><div class="info-label">Email</div><div class="info-value" style="font-size:13px">${customer.email}</div></div>
            <div class="info-item"><div class="info-label">Credit Limit</div><div class="info-value">$${customer.LIMIT_BAL.toLocaleString()}</div></div>
            <div class="info-item"><div class="info-label">Age</div><div class="info-value">${customer.AGE} yrs</div></div>
            <div class="info-item"><div class="info-label">Education</div><div class="info-value" style="font-size:14px">${edu[customer.EDUCATION] || 'N/A'}</div></div>
            <div class="info-item"><div class="info-label">Current Bill</div><div class="info-value">$${customer.BILL_AMT1.toLocaleString()}</div></div>
            <div class="info-item"><div class="info-label">Last Payment</div><div class="info-value">$${customer.PAY_AMT1.toLocaleString()}</div></div>
            <div class="info-item"><div class="info-label">Marital Status</div><div class="info-value" style="font-size:14px">${mar[customer.MARRIAGE] || 'N/A'}</div></div>
        </div>
    `;
}

// ── Check Eligibility ──
function checkCrossEligibility() {
    if (!currentCustomer) return;
    const loadingDiv = document.getElementById('loadingDiv');
    const resultsDiv = document.getElementById('eligibilityResults');

    loadingDiv.classList.add('active');
    resultsDiv.classList.remove('active');

    const features = {
        LIMIT_BAL: currentCustomer.LIMIT_BAL,
        SEX: currentCustomer.SEX || 2,
        EDUCATION: currentCustomer.EDUCATION,
        MARRIAGE: currentCustomer.MARRIAGE,
        AGE: currentCustomer.AGE,
        PAY_1: currentCustomer.PAY_1, PAY_2: currentCustomer.PAY_2,
        PAY_3: currentCustomer.PAY_3, PAY_4: currentCustomer.PAY_4,
        PAY_5: currentCustomer.PAY_5, PAY_6: currentCustomer.PAY_6,
        BILL_AMT1: currentCustomer.BILL_AMT1, BILL_AMT2: currentCustomer.BILL_AMT2,
        BILL_AMT3: currentCustomer.BILL_AMT3, BILL_AMT4: currentCustomer.BILL_AMT4,
        BILL_AMT5: currentCustomer.BILL_AMT5, BILL_AMT6: currentCustomer.BILL_AMT6,
        PAY_AMT1: currentCustomer.PAY_AMT1, PAY_AMT2: currentCustomer.PAY_AMT2,
        PAY_AMT3: currentCustomer.PAY_AMT3, PAY_AMT4: currentCustomer.PAY_AMT4,
        PAY_AMT5: currentCustomer.PAY_AMT5, PAY_AMT6: currentCustomer.PAY_AMT6
    };

    setTimeout(() => {
        fetch(`${API_URL}/predict`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ features })
        })
        .then(r => r.json())
        .then(data => {
            loadingDiv.classList.remove('active');
            displayEligibilityResults(data.predictions);
            resultsDiv.classList.add('active');
        })
        .catch(err => {
            loadingDiv.classList.remove('active');
            alert('Error connecting to backend: ' + err.message + '\nMake sure python app.py is running.');
        });
    }, 500);
}

// ── Display Eligibility Results ──
function displayEligibilityResults(predictions) {
    const resultsDiv = document.getElementById('eligibilityResults');
    const accentColor = getComputedStyle(document.documentElement).getPropertyValue('--bank-accent').trim() || '#3b82f6';

    let html = '<h3 style="display:flex;align-items:center;gap:8px;"><span style="font-size:20px;">📊</span> Cross-Bank Eligibility Assessment</h3>';

    // Local predictions
    html += '<div class="results-grid">';
    predictions.filter(p => !p.is_global).forEach(pred => {
        const isEligible = pred.prediction === 0;
        const riskPct = (pred.risk_probability * 100).toFixed(1);
        const riskClass = pred.risk_probability < 0.33 ? 'low' : pred.risk_probability < 0.66 ? 'medium' : 'high';

        html += `
            <div class="result-card">
                <div class="bank-label">${pred.bank}</div>
                <span class="status-badge ${isEligible ? 'eligible' : 'not-eligible'}">${pred.eligible}</span>
                <div class="risk-info">Risk Score: <strong style="color:var(--text-primary)">${riskPct}%</strong></div>
                <div class="risk-bar"><div class="risk-fill ${riskClass}" style="width:${riskPct}%"></div></div>
                <div class="confidence">Confidence: ${pred.confidence}%</div>
            </div>
        `;
    });
    html += '</div>';

    // Global federated predictions
    const globals = predictions.filter(p => p.is_global);
    if (globals.length > 0) {
        html += `
            <div class="global-section">
                <h4><span style="font-size:20px;">🌐</span> Global Federated Assessment</h4>
                <p class="section-desc">
                    Models trained via <strong>Federated Averaging (FedAvg)</strong> across all 5 banks without sharing raw data.
                    <strong>KAN</strong> uses learnable B-spline activations for superior non-linear risk mapping vs traditional <strong>MLP</strong>.
                </p>
                <div class="global-results-grid">
        `;
        globals.forEach(pred => {
            const isEligible = pred.prediction === 0;
            const riskPct = (pred.risk_probability * 100).toFixed(1);
            const riskClass = pred.risk_probability < 0.33 ? 'low' : pred.risk_probability < 0.66 ? 'medium' : 'high';
            const isKAN = pred.bank.includes('KAN');

            html += `
                <div class="global-card">
                    <div class="model-tag ${isKAN ? 'kan' : 'mlp'}">Federated ${isKAN ? 'KAN' : 'MLP'}</div>
                    <div class="bank-label" style="margin-bottom:8px;">${pred.bank}</div>
                    <span class="status-badge ${isEligible ? 'eligible' : 'not-eligible'}">${pred.eligible}</span>
                    <div class="risk-info" style="margin-top:12px;">Risk: <strong style="color:var(--text-primary)">${riskPct}%</strong></div>
                    <div class="risk-bar"><div class="risk-fill ${riskClass}" style="width:${riskPct}%"></div></div>
                    <div class="confidence">Confidence: ${pred.confidence}%</div>
                </div>
            `;
        });
        html += '</div></div>';
    }

    resultsDiv.innerHTML = html;
}

// ── Allow Enter key to search ──
document.addEventListener('DOMContentLoaded', () => {
    const nameInput = document.getElementById('customerName');
    if (nameInput) {
        nameInput.addEventListener('keypress', e => {
            if (e.key === 'Enter') searchCustomer();
        });
    }
});
