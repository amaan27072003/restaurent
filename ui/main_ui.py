import tkinter as tk
from tkinter import ttk, messagebox
from utils import db_utils, calculator

class RestaurantBillingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Billing Software")
        self.root.geometry("1000x800")
        self.root.configure(bg="#f0f0f0")

        # Get menu items from the database
        self.menu_items_data = db_utils.get_menu_items()
        self.current_order = []
        
        self.create_widgets()
        
    def create_widgets(self):
        """Builds all UI components and their layout."""
        # --- Main Frame and Styles ---
        main_frame = ttk.Frame(self.root, padding="20", style="TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        style = ttk.Style()
        style.configure("TFrame", background="#f0f0f0")
        style.configure("TLabel", background="#f0f0f0", font=("Helvetica", 12))
        style.configure("TButton", font=("Helvetica", 12, "bold"))
        style.configure("Heading.TLabel", font=("Helvetica", 18, "bold"), foreground="#333333")
        
        # --- Top Section: Title and Transaction Type ---
        header_frame = ttk.Frame(main_frame, style="TFrame")
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(header_frame, text="Restaurant Billing Software", style="Heading.TLabel").pack(side=tk.LEFT)
        
        self.transaction_type = tk.StringVar(value="Dine-In")
        transaction_frame = ttk.Frame(header_frame, style="TFrame")
        transaction_frame.pack(side=tk.RIGHT)
        ttk.Radiobutton(transaction_frame, text="Dine-In", variable=self.transaction_type, value="Dine-In").pack(side=tk.LEFT)
        ttk.Radiobutton(transaction_frame, text="Takeaway", variable=self.transaction_type, value="Takeaway").pack(side=tk.LEFT)
        
        # --- Body Section: Menu and Order Panels ---
        body_frame = ttk.Frame(main_frame, style="TFrame")
        body_frame.pack(fill=tk.BOTH, expand=True)

        # Left Panel: Menu
        menu_panel = ttk.LabelFrame(body_frame, text="Menu", padding="10")
        menu_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.menu_tree = ttk.Treeview(menu_panel, columns=("Item", "Price", "GST"))
        self.menu_tree.heading("#0", text="ID")
        self.menu_tree.heading("Item", text="Item Name")
        self.menu_tree.heading("Price", text="Price (₹)")
        self.menu_tree.heading("GST", text="GST (%)")
        self.menu_tree.column("#0", width=40, anchor="center")
        self.menu_tree.column("Item", width=200, anchor="w")
        self.menu_tree.column("Price", width=100, anchor="center")
        self.menu_tree.column("GST", width=80, anchor="center")
        
        for i, item in enumerate(self.menu_items_data):
            self.menu_tree.insert("", "end", iid=i, text=i+1, values=(item[0], f"{item[1]:.2f}", item[2]))
            
        self.menu_tree.pack(fill=tk.BOTH, expand=True)
        
        add_btn = ttk.Button(menu_panel, text="Add to Order", command=self.add_item)
        add_btn.pack(pady=10)

        # Right Panel: Order
        order_panel = ttk.LabelFrame(body_frame, text="Current Order", padding="10")
        order_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.order_tree = ttk.Treeview(order_panel, columns=("Item", "Price", "Quantity", "Total"))
        self.order_tree.heading("#0", text="ID")
        self.order_tree.heading("Item", text="Item Name")
        self.order_tree.heading("Price", text="Unit Price (₹)")
        self.order_tree.heading("Quantity", text="Qty")
        self.order_tree.heading("Total", text="Total (₹)")
        self.order_tree.column("#0", width=40, anchor="center")
        self.order_tree.column("Item", width=200, anchor="w")
        self.order_tree.column("Price", width=100, anchor="center")
        self.order_tree.column("Quantity", width=60, anchor="center")
        self.order_tree.column("Total", width=100, anchor="center")
        self.order_tree.pack(fill=tk.BOTH, expand=True)

        remove_btn = ttk.Button(order_panel, text="Remove Item", command=self.remove_item)
        remove_btn.pack(pady=10)
        
        # --- Bill Summary Section ---
        summary_frame = ttk.Frame(main_frame, padding="10", style="TFrame")
        summary_frame.pack(fill=tk.X, pady=10)

        self.subtotal_label = ttk.Label(summary_frame, text="Subtotal: ₹0.00")
        self.subtotal_label.grid(row=0, column=0, sticky=tk.W, padx=10, pady=5)
        self.gst_label = ttk.Label(summary_frame, text="GST: ₹0.00")
        self.gst_label.grid(row=1, column=0, sticky=tk.W, padx=10, pady=5)
        self.discount_label = ttk.Label(summary_frame, text="Discount: ₹0.00")
        self.discount_label.grid(row=2, column=0, sticky=tk.W, padx=10, pady=5)
        self.total_label = ttk.Label(summary_frame, text="TOTAL: ₹0.00", font=("Helvetica", 16, "bold"))
        self.total_label.grid(row=3, column=0, sticky=tk.W, padx=10, pady=5)
        
        # Payment and Action Buttons
        payment_frame = ttk.Frame(summary_frame, style="TFrame")
        payment_frame.grid(row=0, column=1, rowspan=4, sticky=tk.E, padx=20)
        
        ttk.Label(payment_frame, text="Payment Method:", style="TLabel").pack(anchor="w", pady=(0, 5))
        self.payment_method = tk.StringVar(value="Cash")
        ttk.Radiobutton(payment_frame, text="Cash", variable=self.payment_method, value="Cash").pack(anchor="w")
        ttk.Radiobutton(payment_frame, text="Card", variable=self.payment_method, value="Card").pack(anchor="w")
        ttk.Radiobutton(payment_frame, text="UPI", variable=self.payment_method, value="UPI").pack(anchor="w")

        generate_bill_btn = ttk.Button(payment_frame, text="Generate & Save Bill", command=self.generate_bill)
        generate_bill_btn.pack(pady=(15, 5), fill=tk.X)
        
        clear_btn = ttk.Button(payment_frame, text="Clear Order", command=self.clear_order)
        clear_btn.pack(fill=tk.X)

    def add_item(self):
        """Adds a selected item from the menu to the current order."""
        selected_item = self.menu_tree.focus()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select an item to add.")
            return

        item_index = int(self.menu_tree.item(selected_item)['text']) - 1
        menu_item_details = self.menu_items_data[item_index]
        item_name, price, gst_rate = menu_item_details
        
        # Check if item is already in order to increment quantity
        for item in self.current_order:
            if item['item_name'] == item_name:
                item['quantity'] += 1
                self.update_order_display()
                return

        # Add new item to the order
        self.current_order.append({
            'item_name': item_name,
            'price': price,
            'quantity': 1,
            'gst_rate': gst_rate
        })
        self.update_order_display()
        
    def remove_item(self):
        """Removes a selected item from the current order."""
        selected_item = self.order_tree.focus()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select an item to remove.")
            return

        item_index_to_remove = int(self.order_tree.item(selected_item)['text']) - 1
        
        # Remove item from the list and update display
        self.current_order.pop(item_index_to_remove)
        self.update_order_display()
        
    def update_order_display(self):
        """Clears and re-populates the order treeview and updates totals."""
        self.order_tree.delete(*self.order_tree.get_children())
        for i, item in enumerate(self.current_order):
            total_price = item['price'] * item['quantity']
            self.order_tree.insert("", "end", iid=i, text=i+1, values=(
                item['item_name'], 
                f"{item['price']:.2f}", 
                item['quantity'], 
                f"{total_price:.2f}"
            ))
        
        # Recalculate and update bill summary
        if self.current_order:
            bill_details = calculator.calculate_bill(self.current_order)
            self.subtotal_label.config(text=f"Subtotal: ₹{bill_details['subtotal']:.2f}")
            self.gst_label.config(text=f"GST: ₹{bill_details['gst']:.2f}")
            self.discount_label.config(text=f"Discount: ₹{bill_details['discount']:.2f}")
            self.total_label.config(text=f"TOTAL: ₹{bill_details['total']:.2f}")
        else:
            self.subtotal_label.config(text="Subtotal: ₹0.00")
            self.gst_label.config(text="GST: ₹0.00")
            self.discount_label.config(text="Discount: ₹0.00")
            self.total_label.config(text="TOTAL: ₹0.00")
            
    def generate_bill(self):
        """
        Calculates the final bill, saves the transaction to the database,
        and provides a confirmation message.
        """
        if not self.current_order:
            messagebox.showwarning("Warning", "The order is empty. Please add items first.")
            return
            
        bill_details = calculator.calculate_bill(self.current_order)
        final_total = bill_details['total']
        
        # Save the transaction
        order_id = db_utils.save_order(
            self.current_order,
            final_total,
            self.payment_method.get(),
            self.transaction_type.get()
        )
        
        if order_id:
            messagebox.showinfo(
                "Bill Generated", 
                f"Bill successfully saved!\n"
                f"Order ID: {order_id}\n"
                f"Total Amount: ₹{final_total:.2f}\n"
                f"Payment Method: {self.payment_method.get()}"
            )
            self.clear_order()
        else:
            messagebox.showerror("Error", "Failed to save the bill. Please try again.")

    def clear_order(self):
        """Resets the current order and updates the display."""
        self.current_order = []
        self.update_order_display()