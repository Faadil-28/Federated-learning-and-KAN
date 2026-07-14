# 📋 Changes Log — Federated Banking System

All changes made to the project are documented below.

---

## v2.1 — Global Bank Consolidated Dashboard (2026-07-12)

### 🌐 Unified Global Bank Dashboard
- **Created `GlobalBank_Interface.html`**: A consolidated dashboard aggregating all 19 demo customers from across all 5 bank nodes.
- **Implemented Source Tagging**: Added color-coded badges to search results displaying each customer's original node (e.g. `Bank A` through `Bank E`).
- **Updated Home Page Navigation**: Integrated a full-width crimson themed card for "Global Bank" in the main grid of `index.html`.
- **Modernized Documentation**: Updated all documentation files (`README.md`, `INDEX.md`, `PROJECT_SUMMARY.md`, `QUICKSTART.md`, `5_BANKS_GUIDE.md`, `Structure.md`, `Explain.md`, and `ARCHITECTURE.md`) to reflect the new global bank dashboard.

---

## v2.0 — Complete Frontend Overhaul & Documentation (2026-04-23)

### 🎨 Frontend — Complete UI/UX Redesign

#### New Files Created
| File | Purpose |
|------|---------|
| `styles.css` | Shared design system CSS for the landing page — dark theme, glassmorphism, animations, responsive layout |
| `bank-dashboard.css` | Shared dashboard CSS for all 5 bank interfaces — login, nav, search, results components |
| `bank-shared.js` | Shared JavaScript for all bank interfaces — consolidates duplicate code from 5 HTML files |
| `Structure.md` | Code & function documentation for the entire project |
| `Changes.md` | This changelog file |

#### Redesigned Files
| File | Changes |
|------|---------|
| `index.html` | Complete rewrite — dark premium theme, animated particle background, MLP vs KAN comparison table, federated network visualization, performance metrics bars, tabbed architecture view, privacy banner, getting started guide |
| `BankA_Interface.html` | Complete rewrite — dark theme with blue accent, glassmorphism login, modern dashboard, shared CSS/JS, back-to-home link |
| `BankB_Interface.html` | Complete rewrite — dark theme with emerald accent, same modern structure |
| `BankC_Interface.html` | Complete rewrite — dark theme with violet accent, same modern structure |
| `BankD_Interface.html` | Complete rewrite — dark theme with amber accent, same modern structure |
| `BankE_Interface.html` | Complete rewrite — dark theme with cyan accent, same modern structure |
| `Explain.md` | Major expansion — added Global vs Local model explanation, complete MLP vs KAN proof, FedAvg algorithm code, architecture diagrams, dataset documentation |
| `README.md` | Updated with new structure, deployment instructions, and feature list |

### Design System Changes
- **Theme:** Light blue gradients → Premium dark mode (`#0a0e1a` base)
- **Typography:** System fonts → Inter + JetBrains Mono (Google Fonts)
- **Effects:** Basic shadows → Glassmorphism with `backdrop-filter: blur()`
- **Animations:** Basic slide → Particle backgrounds, scroll-triggered animations, pulsing indicators
- **Layout:** Simple cards → CSS Grid with glass cards, risk bars, status badges
- **Colors:** Basic material colors → Curated palette with HSL-based accents (blue, emerald, violet, amber, cyan)
- **Navigation:** None → Sticky navbar with smooth scroll anchors
- **Responsiveness:** Basic → Full mobile-first responsive design

### Code Architecture Improvements
- **Eliminated duplication:** Extracted shared CSS and JS into `bank-dashboard.css` and `bank-shared.js`
- **Consistent bank interfaces:** All 5 banks now share identical HTML structure, only differing in CSS variables and customer data
- **CSS Custom Properties:** Bank accent colors defined via `--bank-accent` and `--bank-gradient` for easy theming
- **SEO:** Added meta descriptions, proper title tags, semantic HTML to all pages
- **Deployment-ready:** Static frontend files can be deployed to Vercel/Netlify; backend deploys to Render/Railway

### UX Improvements
- Added "← Back to All Banks" link on every bank login page
- Added "Connected" status indicator in dashboard nav
- Added risk progress bars in eligibility results
- Added education and marital status display in customer profiles
- Added Enter key support for search
- Added proper error handling with auto-dismiss
- Improved loading spinner with bank-accent color
- Separated local bank results from global federated results with clear labeling

### Documentation
- `Explain.md` — Expanded with Global vs Local model explanation, complete KAN vs MLP proof
- `Structure.md` — New file documenting all code, functions, data flow, and deployment architecture
- `Changes.md` — This changelog
- `README.md` — Updated with current project state

### What Was NOT Changed (Preserved)
- `app.py` — Backend Flask API (no changes)
- `train_bank_models.py` — scikit-learn training script (no changes)
- `federated_train.py` — Federated training script (no changes)
- All `.csv` data files (no changes)
- All `.pt` model files (no changes)
- All `.pkl` model/scaler files (no changes)
- All `.json` config/metrics files (no changes)
- `requirements.txt` (no changes)
- `model/` directory (no changes)

---

## v1.0 — Original Project
- 5 independent bank HTML interfaces with light-colored themes
- Flask backend with MLP and KAN model serving
- Federated training with FedAvg
- Basic explanation document
