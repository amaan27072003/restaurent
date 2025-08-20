# Restaurant Billing Software

A Python-based application for managing restaurant orders, bill generation, and reporting.

## Objective

Build a Python-based billing system for restaurants that handles order entry, bill generation with tax/discounts, and reporting. The system should support Dine-In and Takeaway modes and save transactions with payment details.

## Tools & Technologies

The following tools and technologies are used in this project:

* **Python:** The core programming language.
* **Tkinter:** A standard Python library used to build the graphical user interface (GUI).
* **SQLite3:** A lightweight, serverless database used for storing the menu and all transactions locally.
* **datetime:** A standard Python module for handling timestamps for each order.
* **csv:** A standard Python module for reading and writing CSV files.

## Folder Structure

The project is organized with a clear folder structure to separate different components:

```
restaurant_billing/
├── app.py              # Main entry point for the application
├── db/
│   └── restaurant.db   # SQLite database file
├── data/
│   ├── menu.csv        # Menu data source
│   ├── sample_bills.json   # Sample test bills
│   └── sales_report.csv    # Generated sales reports
├── ui/
│   └── main_ui.py      # Tkinter GUI code
├── utils/
│   ├── calculator.py   # Bill calculation logic
│   └── db_utils.py     # Database utility functions
└── README.md
```

## How to Create this Project: A Step-by-Step Guide

This guide will walk you through setting up the project from scratch.

### Step 1: Create the Project Folders

First, create a main folder named `restaurant_billing`. Inside this folder, create the following empty sub-folders:
- `db`
- `data`
- `ui`
- `utils`

### Step 2: Create the Files and Paste the Code

Now, create a new, empty file in each of the following locations. Then, copy and paste the corresponding code provided into each file.

* `restaurant_billing/app.py`
* `restaurant_billing/utils/db_utils.py`
* `restaurant_billing/utils/calculator.py`
* `restaurant_billing/ui/main_ui.py`
* `restaurant_billing/data/menu.csv`
* `restaurant_billing/README.md` (the content of this file itself)

*Note: You do not need to add any code to the `db/restaurant.db` file. The application will create the database tables inside it automatically on the first run.*

### Step 3: Run the Application

Once all files are created and populated correctly, open a terminal or command prompt, navigate to the `restaurant_billing` folder, and run the following command:

```bash
python app.py
```

The application will start, automatically creating the database tables and loading the menu from the `menu.csv` file. You will then see the graphical user interface of the billing system.
