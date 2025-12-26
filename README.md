# 🌸 Iris Flower Classification – Machine Learning Project

A complete end-to-end Machine Learning project that classifies Iris flowers using sepal & petal measurements.  
This project includes:
✔ Data preprocessing  
✔ Data visualization  
✔ Model training & comparison  
✔ Best model saving (pkl)  
✔ Deployment using Streamlit UI  

---

## 🚀 Features
- Logistic Regression, Support Vector Machine & Random Forest models compared
- Best accuracy achieved: **100% (Random Forest)**
- Model exported using `joblib` → `models/iris_model.pkl`
- Streamlit web UI for real-time predictions ✨

---

## 🧠 Tech Stack
| Component | Technology |
|----------|-------------|
| Language | Python 3 |
| ML | scikit-learn |
| Data | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Deployment | Streamlit |
| Model Saving | Joblib |

---

## 📂 Project Structure
iris_flower_classifier/
│── app/
│ └── app.py # Streamlit UI
│── data/
│ └── iris.csv # Dataset
│── models/
│ └── iris_model.pkl # Saved ML Model
│── notebooks/
│ └── iris_model.ipynb # ML Notebook
│── README.md
│── requirements.txt

---

## 📈 Model Results

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 96% |
| Support Vector Machine | 96% |
| Random Forest Classifier | **100%** |

---

## 🧪 How to Run Locally

### 1️⃣ Install Dependencies


### 2️⃣ Train Model (Optional)

### 3️⃣ Run Web App
(Use Anaconda python to avoid environment issues)
C:\ProgramData\anaconda3\python.exe -m streamlit run app/app.py
---


---

## 🏁 Output Example
Prediction from UI:
Input:
sepal_length: 5.1
sepal_width: 3.5
petal_length: 1.4
petal_width: 0.2
Result → Iris-setosa


---

## 👑 Author
**Pratham Chaudhary**  
AI/ML Developer – Student at United University, Prayagraj  

---

## ⭐ Show Your Support
If you like this project, consider giving it a **⭐ star on GitHub**!



