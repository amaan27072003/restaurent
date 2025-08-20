# app.py
# Main entry point for the application.
import tkinter as tk
from ui.main_ui import RestaurantBillingApp
from utils import db_utils

def initialize_application():
    """
    Initializes the database and loads the menu, then starts the GUI.
    """
    try:
        # Create database and tables if they don't exist
        db_utils.create_db_and_tables()
        
        # Check if menu is already loaded to avoid duplicates
        conn = db_utils.sqlite3.connect(db_utils.DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM menu')
        if cursor.fetchone()[0] == 0:
            db_utils.load_menu_from_csv()
        conn.close()

        # Start the GUI application
        root = tk.Tk()
        app = RestaurantBillingApp(root)
        root.mainloop()

    except Exception as e:
        print(f"An error occurred during application initialization: {e}")
        # In a real app, you might show a user-friendly error message box here

if __name__ == '__main__':
    initialize_application()
