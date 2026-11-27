# 📊 Customer Eligibility Report

Generated from the Federated Banking System API — all 19 customers evaluated across all models.

---

## ✅ Eligible Customers (17)

These customers are predicted to **NOT default** on their credit. They are safe candidates for loans or credit increases.

| # | Customer | Home Bank | Age | Credit Limit | Risk Score | Risk Level | Confidence | Primary Model |
|---|----------|-----------|-----|-------------|------------|------------|------------|---------------|
| 1 | **John Smith** | Bank A | 35 | $50,000 | 3.45% | Low Risk | 93.11% | GLOBAL (FedAvg KAN) |
| 2 | **Sarah Johnson** | Bank A | 42 | $75,000 | 5.84% | Low Risk | 88.32% | GLOBAL (FedAvg KAN) |
| 3 | **Emily Davis** | Bank A | 31 | $60,000 | 5.79% | Low Risk | 88.41% | GLOBAL (FedAvg KAN) |
| 4 | **David Wilson** | Bank A | 45 | $80,000 | 1.92% | Low Risk | 96.15% | GLOBAL (FedAvg KAN) |
| 5 | **Robert Anderson** | Bank A | 50 | $90,000 | 10.2% | Low Risk | 79.6% | GLOBAL (FedAvg KAN) |
| 6 | **Amanda Taylor** | Bank A | 33 | $55,000 | 2.65% | Low Risk | 94.7% | GLOBAL (FedAvg KAN) |
| 7 | **Alice Johnson** | Bank B | 29 | $45,000 | 12.44% | Low Risk | 75.11% | GLOBAL (FedAvg KAN) |
| 8 | **Thomas Wright** | Bank B | 48 | $95,000 | 8.0% | Low Risk | 84.0% | GLOBAL (FedAvg KAN) |
| 9 | **Victoria Lopez** | Bank B | 36 | $65,000 | 22.16% | Low Risk | 55.69% | GLOBAL (FedAvg KAN) |
| 10 | **Charles Lee** | Bank B | 55 | $110,000 | 14.28% | Low Risk | 71.43% | GLOBAL (FedAvg KAN) |
| 11 | **Margaret Clark** | Bank B | 40 | $72,000 | 3.65% | Low Risk | 92.7% | GLOBAL (FedAvg KAN) |
| 12 | **Patricia Wilson** | Bank C | 44 | $85,000 | 4.22% | Low Risk | 91.56% | GLOBAL (FedAvg KAN) |
| 13 | **Kenneth Garcia** | Bank C | 41 | $75,000 | 0.64% | Low Risk | 98.71% | GLOBAL (FedAvg KAN) |
| 14 | **Daniel Rodriguez** | Bank D | 32 | $55,000 | 3.54% | Low Risk | 92.92% | GLOBAL (FedAvg KAN) |
| 15 | **Laura Martinez** | Bank D | 37 | $68,000 | 3.4% | Low Risk | 93.21% | GLOBAL (FedAvg KAN) |
| 16 | **Jennifer Brown** | Bank E | 34 | $62,000 | 2.32% | Low Risk | 95.37% | GLOBAL (FedAvg KAN) |
| 17 | **George Harris** | Bank E | 46 | $78,000 | -0.11% | Low Risk | 100.23% | GLOBAL (FedAvg KAN) |

## ❌ Not Eligible Customers (2)

These customers are predicted to **default** on their credit based on their payment history and debt levels.

| # | Customer | Home Bank | Age | Credit Limit | Risk Score | Risk Level | Confidence | Primary Model |
|---|----------|-----------|-----|-------------|------------|------------|------------|---------------|
| 1 | **Michael Brown** | Bank A | 38 | $100,000 | 67.26% | High Risk | 34.52% | GLOBAL (FedAvg KAN) |
| 2 | **Jessica Martinez** | Bank A | 28 | $70,000 | 76.33% | High Risk | 52.67% | GLOBAL (FedAvg KAN) |

---

## 📋 Detailed Cross-Bank Breakdown

Each customer is evaluated by all 5 local bank models + 2 global federated models.

### Bank A Customers

#### John Smith (Age: 35, Limit: $50,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 20.61% | Low Risk | 58.78% |
| Bank B | ✅ Eligible | 24.61% | Low Risk | 50.77% |
| Bank C | ✅ Eligible | 20.54% | Low Risk | 58.92% |
| Bank D | ✅ Eligible | 21.4% | Low Risk | 57.2% |
| Bank E | ✅ Eligible | 19.14% | Low Risk | 61.72% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 20.91% | Low Risk | 58.17% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 3.45% | Low Risk | 93.11% |

#### Sarah Johnson (Age: 42, Limit: $75,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 18.12% | Low Risk | 63.76% |
| Bank B | ✅ Eligible | 20.54% | Low Risk | 58.91% |
| Bank C | ✅ Eligible | 18.04% | Low Risk | 63.92% |
| Bank D | ✅ Eligible | 17.13% | Low Risk | 65.74% |
| Bank E | ✅ Eligible | 16.9% | Low Risk | 66.19% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 17.98% | Low Risk | 64.04% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 5.84% | Low Risk | 88.32% |

#### Michael Brown (Age: 38, Limit: $100,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ❌ Not Eligible | 55.61% | Medium Risk | 11.23% |
| Bank B | ❌ Not Eligible | 58.14% | Medium Risk | 16.27% |
| Bank C | ❌ Not Eligible | 60.47% | Medium Risk | 20.94% |
| Bank D | ❌ Not Eligible | 62.89% | Medium Risk | 25.78% |
| Bank E | ❌ Not Eligible | 63.75% | Medium Risk | 27.51% |
| 🌐 GLOBAL (FedAvg MLP) | ❌ Not Eligible | 59.54% | Medium Risk | 19.08% |
| 🌐 GLOBAL (FedAvg KAN) | ❌ Not Eligible | 67.26% | High Risk | 34.52% |

#### Emily Davis (Age: 31, Limit: $60,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 13.74% | Low Risk | 72.52% |
| Bank B | ✅ Eligible | 15.9% | Low Risk | 68.19% |
| Bank C | ✅ Eligible | 11.87% | Low Risk | 76.25% |
| Bank D | ✅ Eligible | 13.34% | Low Risk | 73.31% |
| Bank E | ✅ Eligible | 10.48% | Low Risk | 79.04% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 13.05% | Low Risk | 73.91% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 5.79% | Low Risk | 88.41% |

#### David Wilson (Age: 45, Limit: $80,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 22.57% | Low Risk | 54.85% |
| Bank B | ✅ Eligible | 24.44% | Low Risk | 51.13% |
| Bank C | ✅ Eligible | 21.33% | Low Risk | 57.35% |
| Bank D | ✅ Eligible | 22.32% | Low Risk | 55.36% |
| Bank E | ✅ Eligible | 24.13% | Low Risk | 51.74% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 22.63% | Low Risk | 54.73% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 1.92% | Low Risk | 96.15% |

#### Jessica Martinez (Age: 28, Limit: $70,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ❌ Not Eligible | 61.02% | Medium Risk | 22.04% |
| Bank B | ❌ Not Eligible | 64.53% | Medium Risk | 29.05% |
| Bank C | ❌ Not Eligible | 67.84% | High Risk | 35.68% |
| Bank D | ❌ Not Eligible | 72.25% | High Risk | 44.49% |
| Bank E | ❌ Not Eligible | 71.81% | High Risk | 43.62% |
| 🌐 GLOBAL (FedAvg MLP) | ❌ Not Eligible | 66.86% | High Risk | 33.71% |
| 🌐 GLOBAL (FedAvg KAN) | ❌ Not Eligible | 76.33% | High Risk | 52.67% |

#### Robert Anderson (Age: 50, Limit: $90,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 15.28% | Low Risk | 69.43% |
| Bank B | ✅ Eligible | 16.84% | Low Risk | 66.31% |
| Bank C | ✅ Eligible | 15.74% | Low Risk | 68.51% |
| Bank D | ✅ Eligible | 14.61% | Low Risk | 70.78% |
| Bank E | ✅ Eligible | 18.2% | Low Risk | 63.6% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 15.96% | Low Risk | 68.07% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 10.2% | Low Risk | 79.6% |

#### Amanda Taylor (Age: 33, Limit: $55,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 21.59% | Low Risk | 56.81% |
| Bank B | ✅ Eligible | 24.79% | Low Risk | 50.43% |
| Bank C | ✅ Eligible | 20.41% | Low Risk | 59.18% |
| Bank D | ✅ Eligible | 20.56% | Low Risk | 58.88% |
| Bank E | ✅ Eligible | 17.38% | Low Risk | 65.24% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 20.59% | Low Risk | 58.82% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 2.65% | Low Risk | 94.7% |

### Bank B Customers

#### Alice Johnson (Age: 29, Limit: $45,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 12.33% | Low Risk | 75.34% |
| Bank B | ✅ Eligible | 16.61% | Low Risk | 66.79% |
| Bank C | ✅ Eligible | 11.9% | Low Risk | 76.2% |
| Bank D | ✅ Eligible | 12.99% | Low Risk | 74.02% |
| Bank E | ✅ Eligible | 9.7% | Low Risk | 80.6% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 12.82% | Low Risk | 74.37% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 12.44% | Low Risk | 75.11% |

#### Thomas Wright (Age: 48, Limit: $95,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 13.79% | Low Risk | 72.42% |
| Bank B | ✅ Eligible | 16.3% | Low Risk | 67.41% |
| Bank C | ✅ Eligible | 13.55% | Low Risk | 72.91% |
| Bank D | ✅ Eligible | 12.54% | Low Risk | 74.93% |
| Bank E | ✅ Eligible | 14.59% | Low Risk | 70.83% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 13.9% | Low Risk | 72.2% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 8.0% | Low Risk | 84.0% |

#### Victoria Lopez (Age: 36, Limit: $65,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 32.92% | Low Risk | 34.17% |
| Bank B | ✅ Eligible | 35.9% | Medium Risk | 28.21% |
| Bank C | ✅ Eligible | 31.47% | Low Risk | 37.06% |
| Bank D | ✅ Eligible | 42.1% | Medium Risk | 15.8% |
| Bank E | ✅ Eligible | 33.16% | Medium Risk | 33.67% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 34.09% | Medium Risk | 31.81% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 22.16% | Low Risk | 55.69% |

#### Charles Lee (Age: 55, Limit: $110,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 13.4% | Low Risk | 73.21% |
| Bank B | ✅ Eligible | 14.94% | Low Risk | 70.11% |
| Bank C | ✅ Eligible | 13.69% | Low Risk | 72.61% |
| Bank D | ✅ Eligible | 11.95% | Low Risk | 76.1% |
| Bank E | ✅ Eligible | 16.21% | Low Risk | 67.58% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 13.9% | Low Risk | 72.2% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 14.28% | Low Risk | 71.43% |

#### Margaret Clark (Age: 40, Limit: $72,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 23.14% | Low Risk | 53.71% |
| Bank B | ✅ Eligible | 25.77% | Low Risk | 48.45% |
| Bank C | ✅ Eligible | 22.23% | Low Risk | 55.53% |
| Bank D | ✅ Eligible | 22.06% | Low Risk | 55.88% |
| Bank E | ✅ Eligible | 19.64% | Low Risk | 60.73% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 22.23% | Low Risk | 55.53% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 3.65% | Low Risk | 92.7% |

### Bank C Customers

#### Patricia Wilson (Age: 44, Limit: $85,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 14.43% | Low Risk | 71.13% |
| Bank B | ✅ Eligible | 16.25% | Low Risk | 67.49% |
| Bank C | ✅ Eligible | 13.09% | Low Risk | 73.82% |
| Bank D | ✅ Eligible | 14.09% | Low Risk | 71.81% |
| Bank E | ✅ Eligible | 13.64% | Low Risk | 72.72% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 14.05% | Low Risk | 71.9% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 4.22% | Low Risk | 91.56% |

#### Kenneth Garcia (Age: 41, Limit: $75,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 20.77% | Low Risk | 58.46% |
| Bank B | ✅ Eligible | 25.56% | Low Risk | 48.88% |
| Bank C | ✅ Eligible | 21.53% | Low Risk | 56.94% |
| Bank D | ✅ Eligible | 21.66% | Low Risk | 56.68% |
| Bank E | ✅ Eligible | 20.52% | Low Risk | 58.96% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 21.79% | Low Risk | 56.42% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 0.64% | Low Risk | 98.71% |

### Bank D Customers

#### Daniel Rodriguez (Age: 32, Limit: $55,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 22.88% | Low Risk | 54.23% |
| Bank B | ✅ Eligible | 26.37% | Low Risk | 47.27% |
| Bank C | ✅ Eligible | 22.6% | Low Risk | 54.8% |
| Bank D | ✅ Eligible | 20.74% | Low Risk | 58.51% |
| Bank E | ✅ Eligible | 19.99% | Low Risk | 60.02% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 22.92% | Low Risk | 54.17% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 3.54% | Low Risk | 92.92% |

#### Laura Martinez (Age: 37, Limit: $68,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 14.49% | Low Risk | 71.01% |
| Bank B | ✅ Eligible | 17.41% | Low Risk | 65.17% |
| Bank C | ✅ Eligible | 13.57% | Low Risk | 72.86% |
| Bank D | ✅ Eligible | 14.16% | Low Risk | 71.67% |
| Bank E | ✅ Eligible | 14.06% | Low Risk | 71.89% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 14.66% | Low Risk | 70.68% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 3.4% | Low Risk | 93.21% |

### Bank E Customers

#### Jennifer Brown (Age: 34, Limit: $62,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 11.69% | Low Risk | 76.62% |
| Bank B | ✅ Eligible | 16.42% | Low Risk | 67.16% |
| Bank C | ✅ Eligible | 9.24% | Low Risk | 81.52% |
| Bank D | ✅ Eligible | 12.17% | Low Risk | 75.65% |
| Bank E | ✅ Eligible | 9.69% | Low Risk | 80.63% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 11.42% | Low Risk | 77.15% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | 2.32% | Low Risk | 95.37% |

#### George Harris (Age: 46, Limit: $78,000)

| Model | Eligibility | Risk Score | Risk Level | Confidence |
|-------|------------|------------|------------|------------|
| Bank A | ✅ Eligible | 21.05% | Low Risk | 57.9% |
| Bank B | ✅ Eligible | 25.81% | Low Risk | 48.37% |
| Bank C | ✅ Eligible | 21.66% | Low Risk | 56.67% |
| Bank D | ✅ Eligible | 22.08% | Low Risk | 55.85% |
| Bank E | ✅ Eligible | 21.85% | Low Risk | 56.3% |
| 🌐 GLOBAL (FedAvg MLP) | ✅ Eligible | 22.15% | Low Risk | 55.69% |
| 🌐 GLOBAL (FedAvg KAN) | ✅ Eligible | -0.11% | Low Risk | 100.23% |

---

*Report generated from the Federated Banking System API (FastAPI v3.0) using all 12 models (5 Local MLP + 5 Local KAN + 1 Global MLP + 1 Global KAN).*
*Primary eligibility determined by Global Federated KAN model (most reliable).*
*API Endpoint: `POST http://localhost:8000/api/predict` | Swagger Docs: `http://localhost:8000/docs`*

