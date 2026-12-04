# 🔐 Login Attempt Control System

<p align="center">
  <img src="https://img.shields.io/badge/Domain-Cybersecurity-8A2BE2?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Project-Task%205-success?style=for-the-badge"/>
</p>

<h2 align="center">🛡️ Protecting Accounts Through Smart Login Restrictions</h2>

<p align="center">
  A simple Python-based security system that prevents unauthorized access by limiting repeated incorrect login attempts.
</p>

---

## 📌 About The Project

The **Login Attempt Control System** is a cybersecurity project designed to improve login security by restricting access after multiple incorrect password attempts.

When a user enters incorrect credentials three consecutive times, the system temporarily locks access for 30 seconds before allowing another login attempt.

## ✨ Key Features

- 🔑 Username and password authentication
- 🚫 Maximum of 3 incorrect login attempts
- 🔒 Temporary account lockout
- ⏳ Automatic unlocking after 30 seconds
- 🔄 Login attempt tracking
- 🛡️ Protection against repeated password guessing

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Time Module | Lockout time management |
| While Loop | Repeated login verification |
| If-Else | Credential validation |

## 📂 Project Structure

```text
Login-Attempt-Control-System/
│
├── login_control.py
└── README.md
```

## ▶️ How To Run

**Step 1:** Clone the repository.

```bash
git clone YOUR_REPOSITORY_LINK
```

**Step 2:** Open the project folder.

```bash
cd Login-Attempt-Control-System
```

**Step 3:** Run the program.

```bash
python login_control.py
```

## 🧪 Sample Execution

```text
===== LOGIN ATTEMPT CONTROL SYSTEM =====

Enter username: admin
Enter password: wrong123

Invalid Login!
Attempts remaining: 2

Enter username: admin
Enter password: wrong456

Invalid Login!
Attempts remaining: 1

Enter username: admin
Enter password: wrong789

Invalid Login!
Account Locked!
Wait 30 seconds...

Account Unlocked!
```

## 🎯 Project Objective

To demonstrate how authentication systems use login attempt restrictions and temporary account lockouts to reduce unauthorized access.

## 🌍 Real-World Applications

- Online banking systems
- Email authentication
- E-commerce platforms
- College management portals
- Enterprise login systems

---

<p align="center">
  <b>🔐 Secure Access. Smarter Protection.</b>
  <br/>
  Developed as part of a Cybersecurity Project.
</p>