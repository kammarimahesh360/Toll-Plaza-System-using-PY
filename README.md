# Python Toll Plaza Management System

## Project Overview
The **Python Toll Plaza Management System** is a beginner-friendly Python project that simulates a highway toll collection process. It manages vehicle entries, calculates toll charges, applies FASTag discounts, and generates a final toll collection report.

This project demonstrates Python fundamentals through a practical real-world toll plaza scenario.

## Features
- Display toll plaza information and status.
- Accept multiple vehicle entries.
- Support four vehicle types: Car, Bike, Bus, and Truck.
- Calculate toll charges based on vehicle type.
- Apply a 10% FASTag discount.
- Calculate final payment after discounts.
- Count total vehicles processed.
- Calculate total toll collection.
- Store unique vehicle types.
- Maintain transaction history.
- Generate a final collection report.

## Python Concepts Used

### 1. Python Data Types

| Data Type | Usage |
|---|---|
| Integer (`int`) | Vehicle count and total collection |
| Float (`float`) | Toll rates and discounts |
| String (`str`) | Toll plaza name and vehicle details |
| Boolean (`bool`) | Toll plaza open or closed status |
| List (`list`) | Vehicle types and transaction records |
| Tuple (`tuple`) | Fixed toll rates |
| Set (`set`) | Store unique vehicle types |
| Dictionary (`dict`) | Store toll rates and transaction details |

### 2. Conditional Statements
- `if` – Check toll plaza status and vehicle type.
- `elif` – Check FASTag and user choices.
- `else` – Handle invalid inputs.
- `in` – Validate vehicle types.

### 3. Loops
- **While Loop:** Process multiple vehicle entries until the toll plaza closes.
- **For Loop:** Display available vehicle types and transaction history.

### 4. Operators and Functions
- Arithmetic operators: `+`, `-`, `*`
- Comparison operators: `==`, `!=`
- Membership operator: `in`
- `input()` – Accept user information.
- `print()` – Display information.
- `capitalize()` and `lower()` – Format user input.
- `append()` – Store transaction records.
- `add()` – Add unique vehicle types to a set.

## Toll Rates

| Vehicle Type | Toll Amount |
|---|---:|
| Car | ₹80 |
| Bike | ₹30 |
| Bus | ₹150 |
| Truck | ₹200 |

**FASTag Discount:** 10% on the original toll amount.

## Sample Calculation

For a Car with FASTag:

- Original Toll: ₹80
- FASTag Discount: ₹8
- Final Payment: ₹72

## Technologies Used
- Python 3
- Visual Studio Code
- Git
- GitHub

## How to Run the Project

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open the Python file.
4. Run the following command:

```bash
python toll_plaza_management.py
```

5. Enter the vehicle type when prompted.
6. Select FASTag availability.
7. Continue processing vehicles or close the system.
8. View the final toll collection report.

## Learning Objectives
- Understand all eight basic Python data types.
- Practice loops and conditional statements.
- Learn dictionary-based data storage.
- Understand lists, tuples, and sets.
- Perform basic financial calculations.
- Develop problem-solving skills through a real-world scenario.

## Author
**Mahesh Kammari**

GitHub: https://github.com/kammarimahesh360

---

*This project is developed for learning and practicing Python fundamentals through a real-world toll plaza management scenario.*
