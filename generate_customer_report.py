"""
Generate Customer Eligibility Report
Calls the Flask API for every customer across all 5 banks
and outputs Customer.csv and Customer.md
"""
import requests
import csv
import json

API_URL = "http://localhost:5000/api"

# All customers from the 5 bank interface files
ALL_CUSTOMERS = {
    "Bank A": [
        {"name": "John Smith", "email": "john.smith@email.com", "SEX": 2, "LIMIT_BAL": 50000, "AGE": 35, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": -1, "PAY_4": -1, "PAY_5": 0, "PAY_6": 0, "BILL_AMT1": 3000, "BILL_AMT2": 2800, "BILL_AMT3": 2500, "BILL_AMT4": 2200, "BILL_AMT5": 1900, "BILL_AMT6": 1600, "PAY_AMT1": 2000, "PAY_AMT2": 1900, "PAY_AMT3": 1800, "PAY_AMT4": 1700, "PAY_AMT5": 1600, "PAY_AMT6": 1500},
        {"name": "Sarah Johnson", "email": "sarah.j@email.com", "SEX": 2, "LIMIT_BAL": 75000, "AGE": 42, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 5000, "BILL_AMT2": 4800, "BILL_AMT3": 4500, "BILL_AMT4": 4200, "BILL_AMT5": 3900, "BILL_AMT6": 3600, "PAY_AMT1": 5000, "PAY_AMT2": 4800, "PAY_AMT3": 4500, "PAY_AMT4": 4200, "PAY_AMT5": 3900, "PAY_AMT6": 3600},
        {"name": "Michael Brown", "email": "michael.b@email.com", "SEX": 1, "LIMIT_BAL": 100000, "AGE": 38, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": 2, "PAY_2": 2, "PAY_3": 1, "PAY_4": 1, "PAY_5": 0, "PAY_6": 0, "BILL_AMT1": 8000, "BILL_AMT2": 7500, "BILL_AMT3": 7000, "BILL_AMT4": 6500, "BILL_AMT5": 6000, "BILL_AMT6": 5500, "PAY_AMT1": 3000, "PAY_AMT2": 2800, "PAY_AMT3": 2500, "PAY_AMT4": 2000, "PAY_AMT5": 1500, "PAY_AMT6": 1000},
        {"name": "Emily Davis", "email": "emily.d@email.com", "SEX": 2, "LIMIT_BAL": 60000, "AGE": 31, "EDUCATION": 1, "MARRIAGE": 0, "PAY_1": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 4000, "BILL_AMT2": 3800, "BILL_AMT3": 3600, "BILL_AMT4": 3400, "BILL_AMT5": 3200, "BILL_AMT6": 3000, "PAY_AMT1": 4000, "PAY_AMT2": 3800, "PAY_AMT3": 3600, "PAY_AMT4": 3400, "PAY_AMT5": 3200, "PAY_AMT6": 3000},
        {"name": "David Wilson", "email": "david.w@email.com", "SEX": 1, "LIMIT_BAL": 80000, "AGE": 45, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 6000, "BILL_AMT2": 5800, "BILL_AMT3": 5600, "BILL_AMT4": 5400, "BILL_AMT5": 5200, "BILL_AMT6": 5000, "PAY_AMT1": 6000, "PAY_AMT2": 5800, "PAY_AMT3": 5600, "PAY_AMT4": 5400, "PAY_AMT5": 5200, "PAY_AMT6": 5000},
        {"name": "Jessica Martinez", "email": "jessica.m@email.com", "SEX": 2, "LIMIT_BAL": 70000, "AGE": 28, "EDUCATION": 1, "MARRIAGE": 0, "PAY_1": 3, "PAY_2": 3, "PAY_3": 2, "PAY_4": 2, "PAY_5": 1, "PAY_6": 0, "BILL_AMT1": 7000, "BILL_AMT2": 6800, "BILL_AMT3": 6500, "BILL_AMT4": 6200, "BILL_AMT5": 5900, "BILL_AMT6": 5600, "PAY_AMT1": 2000, "PAY_AMT2": 1800, "PAY_AMT3": 1500, "PAY_AMT4": 1200, "PAY_AMT5": 1000, "PAY_AMT6": 500},
        {"name": "Robert Anderson", "email": "robert.a@email.com", "SEX": 1, "LIMIT_BAL": 90000, "AGE": 50, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 9000, "BILL_AMT2": 8800, "BILL_AMT3": 8500, "BILL_AMT4": 8200, "BILL_AMT5": 7900, "BILL_AMT6": 7600, "PAY_AMT1": 9000, "PAY_AMT2": 8800, "PAY_AMT3": 8500, "PAY_AMT4": 8200, "PAY_AMT5": 7900, "PAY_AMT6": 7600},
        {"name": "Amanda Taylor", "email": "amanda.t@email.com", "SEX": 2, "LIMIT_BAL": 55000, "AGE": 33, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": 0, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 3500, "BILL_AMT2": 3300, "BILL_AMT3": 3100, "BILL_AMT4": 2900, "BILL_AMT5": 2700, "BILL_AMT6": 2500, "PAY_AMT1": 3500, "PAY_AMT2": 3300, "PAY_AMT3": 3100, "PAY_AMT4": 2900, "PAY_AMT5": 2700, "PAY_AMT6": 2500},
    ],
    "Bank B": [
        {"name": "Alice Johnson", "email": "alice.j@email.com", "SEX": 1, "LIMIT_BAL": 45000, "AGE": 29, "EDUCATION": 1, "MARRIAGE": 0, "PAY_1": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": 0, "PAY_5": 0, "PAY_6": -1, "BILL_AMT1": 2500, "BILL_AMT2": 2300, "BILL_AMT3": 2100, "BILL_AMT4": 1900, "BILL_AMT5": 1700, "BILL_AMT6": 1500, "PAY_AMT1": 2500, "PAY_AMT2": 2300, "PAY_AMT3": 2100, "PAY_AMT4": 1900, "PAY_AMT5": 1700, "PAY_AMT6": 1500},
        {"name": "Thomas Wright", "email": "thomas.w@email.com", "SEX": 1, "LIMIT_BAL": 95000, "AGE": 48, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": -1, "PAY_2": -1, "PAY_3": 0, "PAY_4": 0, "PAY_5": 0, "PAY_6": -1, "BILL_AMT1": 10000, "BILL_AMT2": 9800, "BILL_AMT3": 9500, "BILL_AMT4": 9200, "BILL_AMT5": 8900, "BILL_AMT6": 8600, "PAY_AMT1": 10000, "PAY_AMT2": 9800, "PAY_AMT3": 9500, "PAY_AMT4": 9200, "PAY_AMT5": 8900, "PAY_AMT6": 8600},
        {"name": "Victoria Lopez", "email": "victoria.l@email.com", "SEX": 2, "LIMIT_BAL": 65000, "AGE": 36, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": 1, "PAY_2": 1, "PAY_3": 0, "PAY_4": 0, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 5500, "BILL_AMT2": 5300, "BILL_AMT3": 5100, "BILL_AMT4": 4900, "BILL_AMT5": 4700, "BILL_AMT6": 4500, "PAY_AMT1": 3000, "PAY_AMT2": 2800, "PAY_AMT3": 2600, "PAY_AMT4": 2400, "PAY_AMT5": 2200, "PAY_AMT6": 2000},
        {"name": "Charles Lee", "email": "charles.l@email.com", "SEX": 1, "LIMIT_BAL": 110000, "AGE": 55, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 12000, "BILL_AMT2": 11800, "BILL_AMT3": 11500, "BILL_AMT4": 11200, "BILL_AMT5": 10900, "BILL_AMT6": 10600, "PAY_AMT1": 12000, "PAY_AMT2": 11800, "PAY_AMT3": 11500, "PAY_AMT4": 11200, "PAY_AMT5": 10900, "PAY_AMT6": 10600},
        {"name": "Margaret Clark", "email": "margaret.c@email.com", "SEX": 2, "LIMIT_BAL": 72000, "AGE": 40, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 6000, "BILL_AMT2": 5800, "BILL_AMT3": 5600, "BILL_AMT4": 5400, "BILL_AMT5": 5200, "BILL_AMT6": 5000, "PAY_AMT1": 6000, "PAY_AMT2": 5800, "PAY_AMT3": 5600, "PAY_AMT4": 5400, "PAY_AMT5": 5200, "PAY_AMT6": 5000},
    ],
    "Bank C": [
        {"name": "Patricia Wilson", "email": "patricia.w@email.com", "SEX": 2, "LIMIT_BAL": 85000, "AGE": 44, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": -1, "PAY_2": -1, "PAY_3": 0, "PAY_4": 0, "PAY_5": 0, "PAY_6": -1, "BILL_AMT1": 7000, "BILL_AMT2": 6800, "BILL_AMT3": 6500, "BILL_AMT4": 6200, "BILL_AMT5": 5900, "BILL_AMT6": 5600, "PAY_AMT1": 7000, "PAY_AMT2": 6800, "PAY_AMT3": 6500, "PAY_AMT4": 6200, "PAY_AMT5": 5900, "PAY_AMT6": 5600},
        {"name": "Kenneth Garcia", "email": "kenneth.g@email.com", "SEX": 1, "LIMIT_BAL": 75000, "AGE": 41, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": 0, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 6500, "BILL_AMT2": 6300, "BILL_AMT3": 6100, "BILL_AMT4": 5900, "BILL_AMT5": 5700, "BILL_AMT6": 5500, "PAY_AMT1": 6500, "PAY_AMT2": 6300, "PAY_AMT3": 6100, "PAY_AMT4": 5900, "PAY_AMT5": 5700, "PAY_AMT6": 5500},
    ],
    "Bank D": [
        {"name": "Daniel Rodriguez", "email": "daniel.r@email.com", "SEX": 1, "LIMIT_BAL": 55000, "AGE": 32, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 4000, "BILL_AMT2": 3800, "BILL_AMT3": 3600, "BILL_AMT4": 3400, "BILL_AMT5": 3200, "BILL_AMT6": 3000, "PAY_AMT1": 4000, "PAY_AMT2": 3800, "PAY_AMT3": 3600, "PAY_AMT4": 3400, "PAY_AMT5": 3200, "PAY_AMT6": 3000},
        {"name": "Laura Martinez", "email": "laura.m@email.com", "SEX": 2, "LIMIT_BAL": 68000, "AGE": 37, "EDUCATION": 2, "MARRIAGE": 1, "PAY_1": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": 0, "PAY_6": 0, "BILL_AMT1": 5500, "BILL_AMT2": 5300, "BILL_AMT3": 5100, "BILL_AMT4": 4900, "BILL_AMT5": 4700, "BILL_AMT6": 4500, "PAY_AMT1": 5500, "PAY_AMT2": 5300, "PAY_AMT3": 5100, "PAY_AMT4": 4900, "PAY_AMT5": 4700, "PAY_AMT6": 4500},
    ],
    "Bank E": [
        {"name": "Jennifer Brown", "email": "jennifer.b@email.com", "SEX": 2, "LIMIT_BAL": 62000, "AGE": 34, "EDUCATION": 2, "MARRIAGE": 0, "PAY_1": -1, "PAY_2": -1, "PAY_3": 0, "PAY_4": 0, "PAY_5": 0, "PAY_6": 0, "BILL_AMT1": 4500, "BILL_AMT2": 4300, "BILL_AMT3": 4100, "BILL_AMT4": 3900, "BILL_AMT5": 3700, "BILL_AMT6": 3500, "PAY_AMT1": 4500, "PAY_AMT2": 4300, "PAY_AMT3": 4100, "PAY_AMT4": 3900, "PAY_AMT5": 3700, "PAY_AMT6": 3500},
        {"name": "George Harris", "email": "george.h@email.com", "SEX": 1, "LIMIT_BAL": 78000, "AGE": 46, "EDUCATION": 1, "MARRIAGE": 1, "PAY_1": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": 0, "PAY_5": -1, "PAY_6": -1, "BILL_AMT1": 6500, "BILL_AMT2": 6300, "BILL_AMT3": 6100, "BILL_AMT4": 5900, "BILL_AMT5": 5700, "BILL_AMT6": 5500, "PAY_AMT1": 6500, "PAY_AMT2": 6300, "PAY_AMT3": 6100, "PAY_AMT4": 5900, "PAY_AMT5": 5700, "PAY_AMT6": 5500},
    ],
}

def get_features(c):
    """Extract the 23 features in order"""
    return {
        "LIMIT_BAL": c["LIMIT_BAL"], "SEX": c["SEX"],
        "EDUCATION": c["EDUCATION"], "MARRIAGE": c["MARRIAGE"], "AGE": c["AGE"],
        "PAY_1": c["PAY_1"], "PAY_2": c["PAY_2"], "PAY_3": c["PAY_3"],
        "PAY_4": c["PAY_4"], "PAY_5": c["PAY_5"], "PAY_6": c["PAY_6"],
        "BILL_AMT1": c["BILL_AMT1"], "BILL_AMT2": c["BILL_AMT2"],
        "BILL_AMT3": c["BILL_AMT3"], "BILL_AMT4": c["BILL_AMT4"],
        "BILL_AMT5": c["BILL_AMT5"], "BILL_AMT6": c["BILL_AMT6"],
        "PAY_AMT1": c["PAY_AMT1"], "PAY_AMT2": c["PAY_AMT2"],
        "PAY_AMT3": c["PAY_AMT3"], "PAY_AMT4": c["PAY_AMT4"],
        "PAY_AMT5": c["PAY_AMT5"], "PAY_AMT6": c["PAY_AMT6"],
    }

def main():
    rows = []
    
    for bank_name, customers in ALL_CUSTOMERS.items():
        for cust in customers:
            features = get_features(cust)
            try:
                resp = requests.post(f"{API_URL}/predict",
                    json={"features": features}, timeout=10)
                data = resp.json()
                preds = data["predictions"]
            except Exception as e:
                print(f"ERROR for {cust['name']}: {e}")
                continue

            # Get all local bank predictions
            for pred in preds:
                rows.append({
                    "Customer Name": cust["name"],
                    "Home Bank": bank_name,
                    "Email": cust["email"],
                    "Age": cust["AGE"],
                    "Credit Limit": cust["LIMIT_BAL"],
                    "Evaluating Model": pred["bank"],
                    "Is Global": pred["is_global"],
                    "Eligibility": pred["eligible"],
                    "Risk Score (%)": round(pred["risk_probability"] * 100, 2),
                    "Risk Level": pred["risk_level"],
                    "Confidence (%)": pred["confidence"],
                })
            print(f"  OK {cust['name']} ({bank_name}) - {len(preds)} predictions")
    
    # ── Write CSV ──
    csv_path = "Customer.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nOK Written {len(rows)} rows to {csv_path}")

    # ── Write Markdown ──
    md_path = "Customer.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# 📊 Customer Eligibility Report\n\n")
        f.write("Generated from the Federated Banking System API — all 19 customers evaluated across all models.\n\n")
        f.write("---\n\n")

        # Summary: separate eligible vs not eligible (using Global KAN as primary)
        eligible_list = []
        not_eligible_list = []
        
        for bank_name, customers in ALL_CUSTOMERS.items():
            for cust in customers:
                # Find their predictions
                cust_rows = [r for r in rows if r["Customer Name"] == cust["name"] and r["Home Bank"] == bank_name]
                # Use Global KAN if available, else first local
                global_kan = [r for r in cust_rows if "KAN" in r["Evaluating Model"] and r["Is Global"]]
                global_mlp = [r for r in cust_rows if "MLP" in r["Evaluating Model"] and r["Is Global"]]
                locals_only = [r for r in cust_rows if not r["Is Global"]]
                
                primary = global_kan[0] if global_kan else (global_mlp[0] if global_mlp else locals_only[0])
                
                entry = {
                    "name": cust["name"],
                    "bank": bank_name,
                    "age": cust["AGE"],
                    "limit": cust["LIMIT_BAL"],
                    "eligibility": primary["Eligibility"],
                    "risk": primary["Risk Score (%)"],
                    "risk_level": primary["Risk Level"],
                    "confidence": primary["Confidence (%)"],
                    "model": primary["Evaluating Model"],
                    "all_preds": cust_rows,
                }
                if primary["Eligibility"] == "Eligible":
                    eligible_list.append(entry)
                else:
                    not_eligible_list.append(entry)

        # ── ELIGIBLE ──
        f.write(f"## ✅ Eligible Customers ({len(eligible_list)})\n\n")
        f.write("These customers are predicted to **NOT default** on their credit. They are safe candidates for loans or credit increases.\n\n")
        f.write("| # | Customer | Home Bank | Age | Credit Limit | Risk Score | Risk Level | Confidence | Primary Model |\n")
        f.write("|---|----------|-----------|-----|-------------|------------|------------|------------|---------------|\n")
        for i, e in enumerate(eligible_list, 1):
            f.write(f"| {i} | **{e['name']}** | {e['bank']} | {e['age']} | ${e['limit']:,} | {e['risk']}% | {e['risk_level']} | {e['confidence']}% | {e['model']} |\n")
        f.write("\n")

        # ── NOT ELIGIBLE ──
        f.write(f"## ❌ Not Eligible Customers ({len(not_eligible_list)})\n\n")
        f.write("These customers are predicted to **default** on their credit based on their payment history and debt levels.\n\n")
        f.write("| # | Customer | Home Bank | Age | Credit Limit | Risk Score | Risk Level | Confidence | Primary Model |\n")
        f.write("|---|----------|-----------|-----|-------------|------------|------------|------------|---------------|\n")
        for i, e in enumerate(not_eligible_list, 1):
            f.write(f"| {i} | **{e['name']}** | {e['bank']} | {e['age']} | ${e['limit']:,} | {e['risk']}% | {e['risk_level']} | {e['confidence']}% | {e['model']} |\n")
        f.write("\n")

        # ── DETAILED BREAKDOWN ──
        f.write("---\n\n## 📋 Detailed Cross-Bank Breakdown\n\n")
        f.write("Each customer is evaluated by all 5 local bank models + 2 global federated models.\n\n")

        for bank_name, customers in ALL_CUSTOMERS.items():
            f.write(f"### {bank_name} Customers\n\n")
            for cust in customers:
                cust_rows = [r for r in rows if r["Customer Name"] == cust["name"] and r["Home Bank"] == bank_name]
                f.write(f"#### {cust['name']} (Age: {cust['AGE']}, Limit: ${cust['LIMIT_BAL']:,})\n\n")
                f.write("| Model | Eligibility | Risk Score | Risk Level | Confidence |\n")
                f.write("|-------|------------|------------|------------|------------|\n")
                for r in cust_rows:
                    marker = "🌐 " if r["Is Global"] else ""
                    elig_icon = "✅" if r["Eligibility"] == "Eligible" else "❌"
                    f.write(f"| {marker}{r['Evaluating Model']} | {elig_icon} {r['Eligibility']} | {r['Risk Score (%)']}% | {r['Risk Level']} | {r['Confidence (%)']}% |\n")
                f.write("\n")
        
        f.write("---\n\n")
        f.write("*Report generated from the Federated Banking System API using all 12 models (5 Local MLP + 5 Local KAN + 1 Global MLP + 1 Global KAN).*\n")
        f.write("*Primary eligibility determined by Global Federated KAN model (most reliable).*\n")

    print(f"OK Written detailed report to {md_path}")

if __name__ == "__main__":
    print("=" * 60)
    print("Generating Customer Eligibility Report...")
    print("=" * 60)
    main()
    print("\nDone!")
