# 🔐 Random Password Generator (Streamlit App)

## 📌 Overview

The **Random Password Generator** is a web-based application built using **Python and Streamlit** that allows users to generate strong and secure passwords instantly.
It also evaluates the **strength of the generated password** to ensure better security.

---

## 🚀 Features

* ✅ Generate random passwords of customizable length
* ✅ Option to include:

  * Letters (A–Z, a–z)
  * Numbers (0–9)
  * Symbols (!, @, #, etc.)
* ✅ Option to exclude specific characters
* ✅ Password strength checker
* ✅ Visual strength indicator (progress bar)
* ✅ Copy password functionality
* ✅ Clean and interactive UI

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Random module
* String module
* Regular Expressions (re)

---

## 📂 Project Structure

```id="2l2l1g"
project_folder/
│
├── app.py          # Main Streamlit application
└── README.md       # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Install Required Libraries

Run the following command:

```id="frn2q9"
pip install streamlit
```

---

### 2. Run the Application

Navigate to your project folder and run:

```id="s39wqk"
streamlit run app.py
```

---

### 3. Open in Browser

The app will automatically open at:

```id="kz3vfy"
http://localhost:8501
```

---

## 🔧 How It Works

### 🔹 Password Generation

* Users select:

  * Password length
  * Character types (letters, numbers, symbols)
* The app generates a random password using Python’s `random` and `string` modules
* Users can exclude unwanted characters

---

### 🔹 Password Strength Check

The app evaluates password strength based on:

* Length (≥ 8 characters)
* Presence of uppercase letters
* Presence of numbers
* Presence of special characters

---

### 🔹 Strength Levels

| Score | Strength |
| ----- | -------- |
| 1     | Weak     |
| 2     | Medium   |
| 3     | Good     |
| 4     | Strong   |

---

### 🔹 Session State

* The generated password is stored using **Streamlit session state**
* Prevents password loss on page refresh

---

## 📊 Example Output

* Generated password displayed in a code block
* Strength shown using:

  * Progress bar
  * Text feedback

---

## 🔐 Security Note

* This app generates passwords locally
* No data is stored or shared externally
* Safe for learning and personal use

---

## 🔥 Future Improvements

* Add copy-to-clipboard automation
* Add password history
* Add password saving option
* Improve UI design
* Deploy on Streamlit Cloud

---

## 👨‍💻 Author

**Swarang Yende**
