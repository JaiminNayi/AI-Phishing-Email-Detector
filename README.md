# AI Phishing Email Detector  
*A Machine Learning Web Application using Naive Bayes + TF-IDF (CSE368 Project)*

This project is a complete end-to-end phishing email detection system.  
It includes data preprocessing, machine learning model training, and a fully functional Flask-based web application that allows users to input an email and receive a phishing/legitimate prediction with confidence scores.

---

## 1. Project Overview

The goal of this project is to build an AI-powered system that can automatically classify emails as **phishing** or **legitimate**.  
We use:

- **Naive Bayes** (MultinomialNB)  
- **TF-IDF Vectorization**  
- **Flask Web Framework**  
- **Custom Web UI**  

This project fulfills the CSE368 course requirements:
- Dataset preparation  
- Model development & testing  
- AI tool usage  
- Web application implementation  
- Recorded demonstration  

---

## 2. Project Structure

```
CSE368/
│
├── run_app.py                 # Launches the web application
├── requirements.txt           # Python dependency list
├── README.md                  # Project documentation
│
├── src/
│   ├── preprocessing.py       # Cleans and prepares the dataset
│   ├── train.py               # Trains the ML model and exports .pkl files
│   │
│   ├── datasets/              # Raw + processed datasets
│   │     CEAS_08.csv
│   │     Enron.csv
│   │     Ling.csv
│   │     Nigerian_Fraud.csv
│   │     Nazario.csv
│   │     SpamAssassin.csv
│   │     phishing_email.csv
│   │     processed_dataset.csv
│   │
│   ├── models/
│   │     model.pkl            # Trained Naive Bayes model
│   │     vectorizer.pkl       # Trained TF-IDF vectorizer
│   │
│   ├── webapp/
│       ├── app.py             # Flask backend
│       ├── templates/
│       │     index.html       # User interface
│       ├── static/
│             css/style.css    # Frontend styling
│
└── venv/ (optional)           # Python virtual environment
```

---

## 3. Dataset

We use the Kaggle dataset:  
**Phishing Email Dataset — Enron, Ling, CEAS, Nazario, Nigerian Fraud & SpamAssassin**

Dataset link:  
https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset?resource=download

After combining all files, our preprocessing script:
- merges subject + body  
- removes NaN values  
- lowercases all text  
- removes duplicates  
- filters out invalid rows  
- outputs: `processed_dataset.csv`

---

## 4. Installation & Setup

### **Step 1 — Clone the Repository**
```bash
git clone <your-repo-url>
cd CSE368
```

### **Step 2 — Create Virtual Environment**
```bash
python -m venv venv
venv\Scripts\activate     # Windows
```

### **Step 3 — Install Dependencies**
```bash
pip install -r requirements.txt
```

---

## 5. Data Preprocessing

Run the preprocessing script to generate a clean dataset:

```bash
cd src
python preprocessing.py
```

Sample output:

```
data is ready
```

---

## 6. Model Training

Train the Naive Bayes model:

```bash
python train.py
```

This generates:

```
src/models/model.pkl
src/models/vectorizer.pkl
```

Sample output:

```
accuracy: 98.2%
model saved
```

---

## 7. Running the Web Application

From the project root directory:

```bash
python run_app.py
```

Visit in browser:

```
http://127.0.0.1:5000
```

You will see a modern UI where you can paste an email and receive predictions.

---

## 🖥 8. Application Features

### ✔ Clean, modern user interface  
### ✔ Phishing vs Legitimate classification  
### ✔ Confidence score visualization  
### ✔ Live email preview  
### ✔ Fully local — no data is uploaded  
### ✔ End-to-end reproducible ML pipeline  

---

## 9. Technologies Used

- Python 3.11  
- Flask  
- Scikit-Learn  
- Pandas  
- Joblib  
- HTML / CSS  
- TF-IDF  
- Multinomial Naive Bayes  

---

## 10. License

This project is for educational purposes as part of **CSE368 – Introduction to Machine Learning Applications**.

---

## 11. Acknowledgements

- Kaggle dataset contributors  
- CSE368 teaching staff  
- Scikit-learn documentation  

---

CSE368 Project — AI Phishing Detector  
Naive Bayes + TF-IDF + Flask Web Application