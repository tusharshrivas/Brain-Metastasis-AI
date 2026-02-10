# 🧠 AI-Based Early Brain Metastasis Risk Prediction

## 📌 Project Overview

This project develops an Artificial Intelligence system to predict **early brain metastasis risk** using DNA methylation data from brain tumor patients.
The goal is to explore how machine learning can identify hidden genomic patterns that may indicate cancer progression risk.

This project demonstrates a **bioinformatics + AI workflow** including data preprocessing, machine learning modeling, explainable AI, and deployment through a web app.

---

## 🎯 Objectives

* Analyze DNA methylation datasets related to brain tumors
* Build a predictive AI model for metastasis risk
* Apply feature selection and model optimization techniques
* Provide an explainable AI output
* Deploy a simple web interface for prediction

---

## 📊 Dataset Used

**GEO Dataset: GSE36278 (Glioblastoma DNA Methylation Dataset)**

Dataset contains:

* DNA methylation profiles of brain tumor samples
* Genomic markers useful for cancer pattern analysis

⚠️ Note:
The dataset does not directly contain metastasis outcomes.
A **proxy risk label** was created based on methylation patterns for exploratory modeling purposes.

---

## 🤖 Machine Learning Approach

### Data Processing:

* Removed missing values
* Transposed genomic matrix
* Feature selection (SelectKBest)
* Created metastasis risk proxy labels

### Model Used:

* Random Forest Classifier
* Hyperparameter tuning using GridSearchCV
* Cross-validation for performance stability

---

## 📈 Explainable AI Features

* Feature importance visualization
* Identification of influential genomic markers
* Helps interpret AI predictions

---

## 🌐 Deployment

A simple Streamlit web application was built to:

* Upload methylation dataset CSV
* Predict metastasis risk
* Display AI prediction results

Run locally using:

```
streamlit run src/app.py
```

---

## 🛠 Technologies Used

* Python
* Pandas / NumPy
* Scikit-learn
* Matplotlib
* Streamlit
* Joblib

---

## 📁 Project Structure

```
Brain_Metastasis_AI/
│
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── data_loader.py
│   ├── model_training.py
│   └── app.py
├── models/
├── results/
└── README.md
```

---

## ⚠️ Limitations

* Proxy labels used instead of confirmed clinical metastasis outcomes
* Single dataset used
* Model intended for research/demo purposes only
* Not suitable for clinical diagnosis

---

## 🚀 Future Improvements

* Use clinical metastasis outcome datasets
* Multi-modal AI (genomics + imaging)
* Deep learning approaches
* Improved visualization dashboard
* Cloud deployment

---

## 👨‍💻 Author

**Tushar Kumar Shrivas**
Information Technology Student
AI / ML / GenAI Enthusiast

---

## 📬 Contact / Contributions

Feel free to:

* Fork this repository
* Suggest improvements
* Collaborate on biomedical AI projects

---

## ⭐ Disclaimer

This project is for **educational and research purposes only**.
It should not be used for medical decision-making.
