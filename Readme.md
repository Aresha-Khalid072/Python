# Python Basics Practice Program

This is a beginner-level Python script (`first.py`) that demonstrates core Python fundamentals through simple, hands-on examples.

## 📋 What This Program Covers

### 1. Variables
Introduces variables as containers for storing values.

### 2. Strings
- Declaring string variables (`first_name`, `food`, `email`)
- Using **f-strings** to format and print text with embedded variables

### 3. Integers
- Whole number variables (`age`, `quantity`, `no_of_students`)
- Printing them inside formatted strings

### 4. Floats
- Decimal number variables (`price`, `gpa`)

### 5. Booleans
- `True` / `False` values (`is_student`, `for_sale`)
- Using `if` / `else` conditions to check boolean values

### 6. Type Casting
Converting variables from one data type to another using:
- `bool()` — convert to Boolean
- `float()` — convert to Float
- `int()` — convert to Integer

Also demonstrates `type()` to check a variable's current data type.

### 7. `input()` Function
Explains that `input()`:
- Prompts the user to type something
- Always returns the entered data as a **string** (must be cast to `int`/`float` if doing math)

### 8. Mini Exercises
**Exercise 1 — Rectangle Area Calculator**
Takes `length` and `width` as input and calculates the area.

**Exercise 2 — Shopping Cart Program**
Takes an item name, price, and quantity as input, then calculates the total cost.

## ▶️ How to Run

```bash
python first.py
```

> **Note:** This program uses `input()` multiple times, so it needs to run in an **interactive terminal** (not a read-only output panel). 
> If using VS Code with the Code Runner extension, enable **"Run In Terminal"** in settings so you can type your answers:
> - `Ctrl + ,` → search `code-runner run in terminal` → check the box
> 
> Or add this to `settings.json`:
> ```json
> "code-runner.runInTerminal": true
> ```


## 🎯 Learning Goals

By the end of this script, you should understand:
- How to declare and print variables of different types
- How f-strings work for formatted output
- The difference between `str`, `int`, `float`, and `bool`
- How type casting works
- How to collect and use user input with `input()`

---
*Practice file for learning Python fundamentals.*