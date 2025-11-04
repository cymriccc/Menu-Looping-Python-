# 🧭 Menu Looping System (Python)

A simple **Python terminal-based menu program** that allows users to check grades, view their Certificate of Registration (COR), or exit the system — all in a looped menu interface.  
This project demonstrates **menu looping**, **conditional logic**, and **use of Colorama for text styling**.

---

## 💡 Features
- 🧮 **Check Grades** — Displays predefined student grades by ID.  
- 🪪 **Check COR** — Shows basic enrollment details for the entered student.  
- 🚪 **Exit Option** — Gracefully ends the program.  
- 🎨 **Colorful Output** — Uses `colorama` for colored text in the terminal.  
- 🔁 **Looping Menu** — Automatically returns to the menu until the user exits.

---

## 📦 Installation

1. **Clone or Download** this repository.  
   ```bash
   git clone https://github.com/<your-username>/MenuLooping.py.git
   ```
   *(or simply download the ZIP file and extract it)*

2. **Navigate** to the project folder:
   ```bash
   cd MenuLooping
   ```

3. **Install dependencies** (requires Python 3):
   ```bash
   pip install colorama
   ```

4. **Run the program**:
   ```bash
   python MenuLooping.py
   ```

---

## 🧰 Requirements
- Python 3.8 or higher  
- `colorama` library (`pip install colorama`)

---

## 🧠 How It Works
- Displays a looping text-based menu.  
- Prompts the user to select an option (1–3).  
- Processes the input:
  - **1 → Check Grades**
  - **2 → Check COR**
  - **3 → Exit**
- Invalid inputs display an error message and return to the menu.

---

## 🧑‍💻 Example Output

```
====================
    Menu Looping
====================

Menu:
1. Check Grades
2. Check COR (Certificate of Registration)
3. Exit

Enter your choice (1-3): 1
You selected: Check Grades
Enter your name: Carlo
Enter your student ID: 1055147

Hello, Carlo (ID: 1055147)! Here are your grades:
Math: 88
Science: 95
History: 92
```

---

## 🪪 Author
**Carlo**  
🎓 BSIT-MWA Freshman @ National University – MOA  
💻 Interested in Python, web, and mobile development

---

## 📄 License
This project is open source and available under the [MIT License](LICENSE).
