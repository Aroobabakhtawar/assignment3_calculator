# Python GUI Calculator

A desktop calculator application developed in Python using the Tkinter library, built as part of Assignment 3.

## Overview

This project demonstrates the development of a Graphical User Interface (GUI) application in Python. The calculator provides a clean, user-friendly interface and performs all standard arithmetic operations with proper error handling for invalid input.

## Features

| Feature | Description |
|---|---|
| Basic Operations | Addition, Subtraction, Multiplication, Division |
| Decimal Support | Calculations with decimal numbers |
| Percentage | Percentage calculations |
| Clear (C) | Clears the entire display |
| Clear Entry (CE) | Clears the current entry |
| Backspace | Deletes the last entered digit |
| Sign Change (+/-) | Toggles between positive and negative values |
| Error Handling | Displays an error message for invalid operations, such as division by zero |

## Technologies Used

- **Programming Language:** Python
- **GUI Library:** Tkinter
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

## Project Structure

```
assignment3_calculator/
│
├── calculator.py    # Main application file
└── README.md        # Project documentation
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Aroobabakhtawar/assignment3_calculator.git
   ```
2. Open the project folder.
3. Run the application:
   ```bash
   python calculator.py
   ```

## Usage

Click the number and operator buttons to build an expression, then press `=` to view the result. For example:

```
7 + 8 = 15
25 × 4 = 100
50 ÷ 0 = Error
```

## Implementation Details

- The main window is created using Tkinter's `Tk()` class.
- An Entry widget serves as the calculator display.
- Buttons are arranged using the grid layout manager.
- Each button is connected to a function through event handling.
- Invalid expressions are handled gracefully using `try` and `except` blocks, preventing the application from crashing.

## Learning Outcomes

- Designing a GUI layout with Tkinter
- Handling button click events
- Managing user input and application state
- Implementing exception handling
- Publishing a project using Git and GitHub

## Author

**Arooba Bakhtawar**  
GitHub: [@Aroobabakhtawar](https://github.com/Aroobabakhtawar)
