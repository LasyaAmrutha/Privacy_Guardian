
# 🛡️ Privacy Guardian

### Personal Privacy Assessment and Cybersecurity Awareness Dashboard

Privacy Guardian is a Python-based cybersecurity awareness application developed using Streamlit. It helps users understand their digital privacy and identify common security risks through simple assessment tools.

## 🚀 Features

- **Privacy Assessment:** Evaluates basic digital privacy practices and calculates a risk score.
- **Password Security:** Checks password strength using five security criteria.
- **Phishing Detection:** Identifies common phishing indicators in messages and URLs.
- **Security Recommendations:** Provides suggestions to improve digital privacy.
- **Interactive Dashboard:** Displays assessment results through a user-friendly interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Plotly
- Regular Expressions
- Git and GitHub

## 📂 Project Structure

```text
Privacy Guardian/
├── dashboard.py
├── app.py
├── testpassword.py
├── testphishing.py
├── modules/
│   ├── __init__.py
│   ├── password_checker.py
│   └── phishing_checker.py
├── screenshots/
└── .gitignore
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/LasyaAmrutha/Privacy_Guardian.git
```

2. Open the project folder:

```bash
cd Privacy_Guardian
```

3. Install required packages:

```bash
pip install streamlit plotly
```

4. Run the dashboard:

```bash
python -m streamlit run dashboard.py
```

## 📸 Screenshots

## 📸 Screenshots

### 1. Dashboard
![Dashboard](screenshots/01_Dashboard.png)

### 2. Privacy Assessment
![Privacy Assessment](screenshots/02_Privacy_Assessment.png)

### 3. Password Security
![Password Security](screenshots/03_Password_Security.png)

### 4. Phishing Detection - Suspicious Message
![Phishing Detection](screenshots/04_Phishing_Suspicious.png)

### 5. Phishing Detection - Normal Message
![Normal Message](screenshots/05_Phishing_Normal.png)

### 6. Recommendations
![Recommendations](screenshots/06_Recommendations.png)


Add your project screenshots here.

## 🎯 Project Objective

The main objective is to create awareness about digital privacy, password security and phishing threats through a simple interactive application.

## 🔮 Future Enhancements

- Advanced phishing URL analysis.
- Integration with threat intelligence sources.
- Improved password security analysis.
- More detailed privacy reports.
- Machine learning-based threat detection.

## ⚠️ Disclaimer

This project is developed for educational and cybersecurity awareness purposes. Its basic rule-based checks do not guarantee that a password, message or website is completely safe.

## 👩‍💻 Developer

**Lasya Amrutha**

Cybersecurity Student
