# 🔐 AI-Powered Zero Trust Secure Communication System

## 📌 Overview

The AI-Powered Zero Trust Secure Communication System is a cybersecurity-focused messaging platform that integrates Machine Learning, Encryption, Authentication, and Audit Logging to ensure secure communication.

It follows a Zero Trust Architecture, meaning:

> No message or user is trusted by default — every action is verified, analyzed, and secured.

The system classifies messages using AI, encrypts them before storage, and ensures secure retrieval with full audit tracking.

---

## 🚀 Features

- 🔐 Secure User Authentication (Register/Login)
- 🧠 AI-Based Message Classification:
  - Normal
  - Sensitive
  - Critical
- 🔒 End-to-End Encryption using Fernet (AES-based)
- 💬 Secure Messaging System (Send & Receive)
- 🗄️ SQLite Database Integration
- 📊 Audit Logging System
- 🖥️ Streamlit Web Dashboard
- ⏰ IST Timestamp Support
- 🛡️ Zero Trust Security Architecture

---

## 🏗️ System Architecture

User → Streamlit UI (app.py) → Authentication → AI Classifier → Encryption Layer → Message Handler → SQLite Database → Audit Logs → UI Display

---

## 🧠 AI Model

- Vectorization: TF-IDF
- Model: Logistic Regression
- Classes:
  - Normal → Low Risk
  - Sensitive → Medium Risk
  - Critical → High Risk

### Risk Scoring

| Class     | Risk Score |
|----------|-----------|
| Normal    | 10        |
| Sensitive | 60        |
| Critical  | 95        |

---

## 🔒 Security Model

- Zero Trust Architecture (nothing is trusted by default)
- AI-based risk detection for every message
- AES-based encryption using Fernet
- No plaintext sensitive data stored
- Full audit logging for traceability
- Secure decryption only at retrieval time

---

## 🧰 Tech Stack

Python, Streamlit, Scikit-learn, Pandas, Cryptography (Fernet), SQLite, Joblib, Pytz

---

## 📁 Project Structure

zero_trust_ai_system/
│
├── app.py
├── config/
├── auth/
├── ai_model/
├── security/
├── messaging/
├── database/
├── logs/
├── requirements.txt
└── README.md

---

## ⚙️ Installation

### 1. Clone Repository
git clone https://github.com/yourusername/zero-trust-ai-system.git  
cd zero_trust_ai_system  

### 2. Install Dependencies
pip install streamlit scikit-learn pandas numpy cryptography joblib pytz  

### 3. Initialize Database
python -c "from database.db import init_db; init_db()"  

### 4. Train AI Model
python -m ai_model.train_model  

### 5. Run Application
streamlit run app.py  

---

## 💬 How It Works

1. User registers or logs in  
2. Sends a message  
3. AI classifies message risk level  
4. Message is encrypted  
5. Stored in database  
6. Receiver decrypts message  
7. Audit logs track everything  

---

## 📊 Example Flow

User A → Send Message → AI Classify → Encrypt → Store → User B Reads → Decrypt → Display  

---

## 🧪 Testing

- Normal message → Low risk  
- Sensitive message → Medium risk  
- Critical message → High risk  
- Inbox → decrypted messages  
- Audit logs → full tracking  

---

## 📈 Future Enhancements

- Real-time chat (WebSockets)
- Cloud deployment (AWS / Render)
- BERT-based AI upgrade
- Role-based access control (RBAC)
- Mobile application
- Intrusion detection system

---

## 👨‍💻 Author
DUSHYAN 
Internship Project — AI + Cybersecurity + Python Development

---

## 🏁 Conclusion

This project demonstrates a complete secure communication system combining:

- Artificial Intelligence  
- Encryption Systems  
- Zero Trust Architecture  
- Full Stack Python Development  

It is designed for real-world cybersecurity understanding and internship-level demonstration.