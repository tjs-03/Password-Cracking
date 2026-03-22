🔐 Password Cracking & Credential Attack Suite

📌 Project Overview

This project demonstrates how password cracking techniques work in a controlled lab environment using Python. It simulates real-world password attacks like dictionary attack and brute-force logic to highlight the importance of strong password security.

---

🎯 Objectives

- Understand password hashing (SHA-256)
- Generate custom wordlists
- Perform dictionary-based password cracking
- Simulate brute-force logic
- Analyze password strength

---

🛠️ Technologies Used

- Operating System: Kali Linux
- Language: Python 3
- Library: hashlib
- Techniques: Dictionary Attack, Brute Force
- Environment: Virtual Lab

---

⚙️ Project Workflow

1. Generate Wordlist
2. Convert Password to Hash
3. Run Dictionary Attack
4. Compare Hash Values
5. Identify Password Match
6. Generate Security Report

---

📂 Project Structure

password_project/
│── hash_generator.py
│── wordlist_generator.py
│── password_cracker.py
│── wordlist.txt
│── README.md

---

▶️ How to Run

Step 1: Clone Repository

git clone https://github.com/your-username/password_project.git
cd password_project

Step 2: Run Hash Generator

python hash_generator.py

Step 3: Generate Wordlist

python wordlist_generator.py

Step 4: Run Password Cracker

python password_cracker.py

---

📸 Sample Output

- Hash generated using SHA-256
- Wordlist created successfully
- Password matched using dictionary attack

---

🔐 Security Insights

- Weak passwords are easily cracked
- Predictable patterns (name + DOB) are risky
- Strong passwords significantly increase security

---

🛡️ Recommendations

- Use at least 12-character passwords
- Include uppercase, lowercase, numbers, symbols
- Enable Multi-Factor Authentication (MFA)
- Use secure hashing (bcrypt, Argon2)

---

⚠️ Disclaimer

This project is developed for educational purposes only.
Do not use these techniques on unauthorized systems.

---

👨‍💻 Author

Tejas Dihora
Cyber Security Student
