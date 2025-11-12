# E. coli Ciprofloxacin Resistance Predictor  
**High Clinical Impact • XGBoost • Personalized Antibiotic Guidance**

[![GitHub](https://img.shields.io/badge/GitHub-View%20Code-blue?logo=github)](https://github.com/yourname/ecoli-drug-resistance-ai)  
![Python](https://img.shields.io/badge/Python-3.11-blue)  
![Flask](https://img.shields.io/badge/Flask-Web%20App-green)  
![License](https://img.shields.io/badge/License-MIT-green)

---

## Project Overview  
A **machine learning diagnostic tool** that predicts **Ciprofloxacin Resistance (R) vs Susceptibility (S/I)** in *E. coli* from clinical UTI samples.  
Uses **age, gender, and 5 key antibiotic resistance markers** (one per drug class) to deliver **accurate, actionable guidance** for **urinary tract and intra-abdominal infections**.

---

## Key Features  
- **XGBoost Classifier** → **Strong real-world performance**  
- **Balanced Dataset**:  
  - Resistant: **816**  
  - Susceptible/Intermediate: **540**  
- **Smart Feature Selection**:  
  - Correlation analysis → **1 antibiotic per class**  
  - Avoids multicollinearity, preserves signal  
- **Interactive Web UI** → Flask + HTML  
- **Real-Time Prediction** with probability  
- **Clinically Relevant** → Guides antibiotic choice  

---

## Live Demo (Local Run)  
Run `python app.py` → Open: [http://127.0.0.1:5000](http://127.0.0.1:5000)  
*(Input patient data → get resistance risk instantly)*

---

## Model Performance  
| Metric | Score |
|-------|--------|
| **ROC-AUC** | `0.865` |
| **Average Precision (AP)** | `0.893` |
| **Accuracy** | `~87%` |
| **Balanced Prevalence** | R: 816, S/I: 540 |

---

## How to Run Locally  

```bash
git clone https://github.com/yourname/ecoli-drug-resistance-ai.git
cd ecoli-drug-resistance-ai
pip install -r requirements.txt
python app.py