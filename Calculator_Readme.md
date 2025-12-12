Calculator App (Python Terminal Application)

A fully interactive terminal-based calculator that supports basic and advanced arithmetic operations, settings customization, reusable results, and robust input validation.

This project provides an educational example of how to build menu-driven Python applications with error handling, user settings, and operational state management.

## Features

### Arithmetic Operations
Supports 9 operations:
- Addition  
- Subtraction  
- Multiplication  
- Division  
- Floor Division  
- Modulus  
- Exponential (`e^x`)  
- Power (`base^exp`)  
- Logarithm (`log_base(num)`)

### Result Reuse System
After an operation:
- Results are saved automatically.
- If a previous result exists, the user can reuse it as `num1` or `num2` in the next operation.

### Settings Menu
Users can:
- View current calculator settings  
- Change decimal precision (0–9 places)  
- Return to main menu  

### Quit Shortcuts
At any input prompt, the user may type:

quit / q / exit / e

to cancel the current operation or exit menus.

### Input Validation & Robust Error Handling
Built-in protection against:
- Invalid numeric input  
- Zero division  
- Invalid logarithm values  
- Overflow errors  
- Wrong menu selections  


## Project Structure

calculator_app_final.py
Calculator_Readme.md


## How to Run

### Prerequisites
- Python 3.x  
- No external libraries required (only uses `math` module)

### Run Command
```bash
python calculator_app_final.py
```

## Usage Guide

### Main Menu

===== Calculator Main Menu =====
1. Calculator
2. Settings
3. Exit
================================


### 1. Calculator Menu

===== Arithmetic Menu =====
1. Add
2. Sub
3. Mul
4. Div
5. FloorDiv
6. Mod
7. Exp
8. Pow
9. Log
10. Return
===========================
```

Enter any number (1–10) to start an operation.

---

## Reusing Previous Results

Previous Result available: <value>

===== Reuse Result Menu =====
1. Yes
2. No
==============================
Do you want to reuse this result:


If Yes, choose where to apply it:

1. num1
2. num2



## ⚙️ Settings Menu

===== Settings Menu =====
1. View Settings
2. Edit Settings
3. Return to Main Menu
=========================


### Editing Decimal Precision
You can change how many decimal places results display (0–9):

Enter a new value for decimal places (0-9):



## Error Handling Summary

| Issue | Response |

| Non-numeric input | “Error: user response is not a number” |
| Division by zero | Division error message |
| Invalid logarithm inputs | Shows correct value ranges |
| Menu number out of range | Displays valid menu range |
| Overflow in exponential | Shows overflow warning |

