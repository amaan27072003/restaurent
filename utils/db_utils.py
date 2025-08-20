# utils/db_utils.py
# Contains all functions for database interaction using SQLite3.

import sqlite3
import csv
from datetime import datetime

# --- Constants ---
DATABASE_PATH = 'db/restaurant.db'
MENU_CSV_PATH = 'data/menu.csv'

def create_db_and_tables():
    """
    Creates the database and all necessary tables (menu, orders, order_items).
    This function should be called at application startup.
    """
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        # Create the menu table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS menu (
                id INTEGER PRIMARY KEY,
                item_name TEXT NOT NULL,
                category TEXT,
                price REAL,
                gst_rate REAL
            )
        ''')

        # Create the orders table for transaction details
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_date TEXT NOT NULL,
                order_time TEXT NOT NULL,
                total_amount REAL,
                payment_method TEXT,
                transaction_type TEXT -- 'Dine-In' or 'Takeaway'
            )
        ''')

        # Create the order_items table to link items to specific orders
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS order_items (
                item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER,
                item_name TEXT,
                quantity INTEGER,
                unit_price REAL,
                FOREIGN KEY (order_id) REFERENCES orders(order_id)
            )
        ''')

        conn.commit()
        print("Database and tables created successfully.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

def load_menu_from_csv(csv_path=MENU_CSV_PATH):
    """
    Loads menu items from a CSV file into the 'menu' table.
    """
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        with open(csv_path, 'r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                cursor.execute('''
                    INSERT INTO menu (item_name, category, price, gst_rate)
                    VALUES (?, ?, ?, ?)
                ''', (row['item_name'], row['category'], float(row['price']), float(row['gst'])))
        
        conn.commit()
        print("Menu loaded from CSV successfully.")
    except FileNotFoundError:
        print(f"Error: menu.csv not found at {csv_path}")
    except (csv.Error, ValueError) as e:
        print(f"Error reading or parsing menu.csv: {e}")
    except sqlite3.Error as e:
        print(f"Database error while loading menu: {e}")
    finally:
        if conn:
            conn.close()

def get_menu_items():
    """
    Fetches all menu items from the database.
    
    Returns:
        A list of tuples, where each tuple represents a menu item.
    """
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT item_name, price, gst_rate FROM menu')
        menu_items = cursor.fetchall()
        return menu_items
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return []
    finally:
        if conn:
            conn.close()

def save_order(order_items, total_amount, payment_method, transaction_type):
    """
    Saves a completed order and its items to the database.
    
    Args:
        order_items (list): A list of dictionaries for each item in the order.
        total_amount (float): The final calculated total for the bill.
        payment_method (str): 'Cash', 'Card', or 'UPI'.
        transaction_type (str): 'Dine-In' or 'Takeaway'.
    """
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Save the main order details
        order_date = datetime.now().strftime('%Y-%m-%d')
        order_time = datetime.now().strftime('%H:%M:%S')
        cursor.execute('''
            INSERT INTO orders (order_date, order_time, total_amount, payment_method, transaction_type)
            VALUES (?, ?, ?, ?, ?)
        ''', (order_date, order_time, total_amount, payment_method, transaction_type))
        
        # Get the ID of the newly created order
        order_id = cursor.lastrowid
        
        # Save each item associated with the order
        for item in order_items:
            cursor.execute('''
                INSERT INTO order_items (order_id, item_name, quantity, unit_price)
                VALUES (?, ?, ?, ?)
            ''', (order_id, item['item_name'], item['quantity'], item['price']))
            
        conn.commit()
        print(f"Order {order_id} saved successfully.")
        return order_id
        
    except sqlite3.Error as e:
        print(f"Database error saving order: {e}")
        return None
    finally:
        if conn:
            conn.close()
