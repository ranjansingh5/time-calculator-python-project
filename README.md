# ⏰ Time Calculator – Python Project
## 📌 Project Overview
This project implements a Time Calculator function in Python that adds a given duration to a start time in 12-hour clock format. The program correctly handles AM/PM transitions, day changes, and optional weekday calculations without using any external libraries.

The project is built according to the FreeCodeCamp Scientific Computing with Python challenge requirements.

---

## 🔗 Table of Contents

- [Features](features)
- [Example Usage](example-usage)
- [Example Output](example-output)
- [Project Structure](project-structure)
- [Test Cases Covered](test-cases-covered)
- [Concepts Used](concepts-used)
- [Learning Outcome](learning-outcome)

---

## ✨ Features

- Adds hours and minutes to a 12-hour formatted start time
- Correctly switches between AM and PM
- Handles next day and multiple days later
- Calculates and displays the resulting weekday (optional)
- Case-insensitive handling of weekday input
- Works for very large durations (hundreds of hours)
- No Python libraries used (pure Python logic)

---

## ▶️ Example Usage
print(add_time('3:30 PM', '2:12'))

print(add_time('11:55 AM', '3:12'))

print(add_time('10:10 PM', '3:30'))

print(add_time('11:43 PM', '24:20', 'tueSday'))

print(add_time('6:30 PM', '205:12'))

print(add_time('3:00 PM', '3:10'))

print(add_time('11:30 AM', '2:32', 'Monday'))

print(add_time('10:10 PM', '3:30'))

print(add_time('11:43 PM', '24:20', 'tueSday'))

---

## ✅ Example Output

5:42 PM

3:07 PM

1:40 AM (next day)

12:03 AM, Thursday (2 days later)

7:42 AM (9 days later)

6:10 PM

2:02 PM, Monday

1:40 AM (next day)

12:03 AM, Thursday (2 days later)

---

## 🗂️ Project Structure
time_calculator


├── time_calculator.py   # Contains add_time function

└── README.md            # Project documentation

---

## 🧪 Test Cases Covered

- The function correctly passes all FreeCodeCamp test cases including:
- Same day results
- Next day results
- Multiple days later
- AM/PM switching at 12:00
- Weekday calculations
- Large duration handling
- Zero duration handling

---

## 🧩 Concepts Used

- String parsing and manipulation
- Integer arithmetic and time conversion
- Conditional logic (AM/PM, days later)
- Lists for weekday cycling
- Modular arithmetic

---

## 🎯 Learning Outcome

- This project strengthens understanding of:
- Time calculations in programming
- Working with strings and formats
- Handling edge cases in logic
- Writing clean, reusable Python functions

---

## 👨‍💻 Author

**Ranjan Singh**

📧Email: singhranjano602@gmail.com

🔗[linkedIn](https://www.linkedin.com/in/ranjan-singh-699735354/)