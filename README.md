# 📚 Library Management System

A menu-driven **Library Management System** developed in Python using **Object-Oriented Programming (OOP)** principles. This application allows users to manage books, register members, borrow and return books, and generate simple library reports through a command-line interface.

---

## 📌 Project Overview

The Library Management System is designed to simulate the basic operations of a real-world library. It enables librarians to maintain book records, manage members, and track book borrowing with due dates.

This project demonstrates the use of Python classes, objects, dictionaries, loops, conditional statements, and the `datetime` module.

---

## ✨ Features

- 📖 Add new books
- ❌ Remove books
- 🔍 Search books by title or author
- 👤 Register library members
- 📚 Borrow books
- 🔄 Return books
- 📋 View all books
- 👥 View all registered members
- 📅 Automatic due date calculation (14 days)

---

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Command Line Interface (CLI)
- `datetime` module

---

## 📂 Project Structure

```
Library-Management-System/
│
├── lib.py          # Main Python program
├── README.md       # Project documentation
└── LICENSE         # (Optional)
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Library-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Library-Management-System
```

### 3. Run the application

```bash
python lib.py
```

---

## 📋 Menu Options

```
========= City Library Menu =========

1. Add a book
2. Remove a book
3. Search for a book
4. Register a member
5. Borrow a book
6. Return a book
7. List all books
8. List all members
0. Exit
```

---

## 🏗️ Project Architecture

### 📖 Book Class

Stores book details such as:

- ISBN
- Title
- Author
- Total copies
- Available copies

### 👤 Member Class

Stores member information including:

- Member ID
- Member Name
- Borrowed Books
- Due Dates

### 🏛️ Library Class

Handles all library operations:

- Book Management
- Member Management
- Borrowing
- Returning
- Searching
- Reports

---

## 🔄 Program Workflow

1. Start the application.
2. Display the main menu.
3. Accept the user's choice.
4. Perform the selected operation.
5. Repeat until the user selects **Exit**.

---

## 📸 Sample Output

```
========= City Library Menu =========

1. Add a book
2. Remove a book
3. Search for a book
4. Register a member
5. Borrow a book
6. Return a book
7. List all books
8. List all members
0. Exit

Enter your choice: 1

Enter ISBN: 9781234567890
Enter Title: Python Basics
Enter Author: John Smith
Enter Number of Copies: 5

Added Successfully!
```

---

## 🧠 Python Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors (`__init__`)
- Methods
- Dictionaries
- Lists
- Loops
- Conditional Statements
- User Input
- String Formatting (f-strings)
- Date and Time (`datetime`, `timedelta`)

---

## 🚀 Future Improvements

- 💾 Save data to a database (SQLite/MySQL)
- 📁 Store records in CSV or JSON files
- 🔐 User authentication (Admin/Librarian)
- 💰 Fine calculation for overdue books
- 📊 Dashboard with statistics
- 🖥️ Graphical User Interface (Tkinter or PyQt)
- 🌐 Web version using Flask or Django
- 📱 Barcode or QR code support
- 📧 Email reminders for due dates

---

## 🎯 Learning Outcomes

This project helped me understand:

- Designing applications using Object-Oriented Programming
- Managing data using dictionaries and objects
- Building menu-driven console applications
- Working with Python's `datetime` module
- Implementing borrowing and return logic
- Organizing code into reusable classes and methods

---

## 👨‍💻 Author

**Navadeep Killada**

GitHub: https://github.com/navadeepkillada

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.

Feedback and suggestions are always welcome!
