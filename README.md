# 🛡 Credit Card Fraud Detection System

An end-to-end Machine Learning project that detects fraudulent credit card transactions using imbalanced classification techniques and provides insights through a Streamlit dashboard.

---

## 📌 Overview

Credit card fraud is a rare but high-impact problem in financial systems. Traditional rule-based systems fail to adapt to evolving fraud patterns.

This project builds a machine learning-based fraud detection system that identifies suspicious transactions, handles highly imbalanced data, and provides real-time predictions with visual analytics.

---

## 🎯 Objective

The goal of this project is to:
- Detect fraudulent credit card transactions accurately
- Handle severe class imbalance in the dataset
- Build a robust machine learning pipeline
- Provide interpretable results and insights
- Visualize fraud patterns through a dashboard

---

## 🧠 Machine Learning Approach

The system follows a standard ML pipeline:

- Data preprocessing and cleaning  
- Feature scaling  
- Handling class imbalance using SMOTE  
- Training a Random Forest classifier  
- Model evaluation using classification metrics  
- Saving trained model for deployment  

Random Forest is chosen for its strong performance on structured tabular data and robustness to feature variations.

---

## 📊 Dataset

- Source: Kaggle / Simulated Credit Card Dataset  
- Type: Transaction-based tabular data  
- Target variable:
  - 0 → Legitimate transaction  
  - 1 → Fraudulent transaction  

The dataset is highly imbalanced, with fraud cases being extremely rare.

---

## ⚙️ Tech Stack

- Python  
- Pandas, NumPy  
- Scikit-learn  
- Imbalanced-learn (SMOTE)  
- Matplotlib, Seaborn  
- Streamlit  
- Joblib  

---

## 📈 Evaluation Metrics

The model is evaluated using:

- Precision → Accuracy of fraud prediction  
- Recall → Ability to detect fraud cases  
- F1 Score → Balanced performance metric  
- Confusion Matrix → Error analysis  
- ROC Curve → Model discrimination ability  

Evaluation reports are saved in the outputs folder.

---

## 🖥 Application Features

The Streamlit dashboard provides:

- Live fraud detection system  
- Transaction risk scoring  
- Fraud analytics overview  
- Interactive visualizations  
- Clean and responsive UI  

It simulates a real-time fraud monitoring system similar to banking dashboards.

---

## 📁 Project Structure

Credit-Card-Fraud-Detection/
├── data/                Dataset files  
├── notebooks/           EDA and experimentation  
├── src/                 Training and preprocessing scripts  
├── models/              Saved ML models  
├── outputs/             Evaluation reports  
├── images/              Visual outputs for documentation  
├── main.py              Streamlit application  
├── README.md            Project documentation  
└── requirements.txt     Dependencies  

---

## 🚀 How to Run

Install dependencies:
pip install -r requirements.txt

Train the model:
python src/train_model.py

Run the application:
streamlit run main.py

---

## 💡 Key Highlights

- End-to-end machine learning pipeline  
- Real-world fraud detection use case  
- Imbalanced dataset handling using SMOTE  
- Interactive Streamlit dashboard  
- Modular and production-style project structure  

---

## 🔮 Future Improvements

- Deep learning-based fraud detection  
- Real-time streaming transaction analysis  
- FastAPI backend integration  
- Cloud deployment (AWS / Render / Streamlit Cloud)  
- Model monitoring and versioning system  

---

## 👨‍💻 Author

This project is built as a portfolio-level Machine Learning system demonstrating skills in Data Science, AI/ML engineering, and real-world system design.

---

