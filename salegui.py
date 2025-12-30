import tkinter as tk
from tkinter import ttk, messagebox
# Importing backend logic from your provided files
from store import get_item_by_code
from sales import calculate_sub_total, calculate_grand_total, calculate_tax, calculate_payable_total

class POSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("POS - Sales")
        self.root.geometry("450x650")
        self.root.configure(bg="#e1e8ed") # Light blue-gray background
        
        # Internal state to track the order list subtotals and tax rate
        self.cart_subtotals = []
        self.tax_rate = 0.15 

        # --- i. Design User Interface ---
        
        # Add item Section (LabelFrame)
        add_frame = tk.LabelFrame(self.root, text="Add item", padx=10, pady=10, 
                                 bg="#ffffff", fg="#2c3e50", font=("Arial", 10, "bold"))
        add_frame.pack(fill="x", padx=15, pady=10)

        # Code Entry and Search Button
        tk.Label(add_frame, text="Code", bg="#ffffff").grid(row=0, column=0, sticky="w")
        self.ent_code = tk.Entry(add_frame, bg="#f9f9f9")
        self.ent_code.grid(row=0, column=1, padx=5, pady=5)
        self.btn_search = tk.Button(add_frame, text="🔍 Search", command=self.search_item,
                                   bg="#3498db", fg="white", relief="flat", padx=10)
        self.btn_search.grid(row=0, column=2, padx=5)

        # Item Name Display (Read-only)
        tk.Label(add_frame, text="Item", bg="#ffffff").grid(row=1, column=0, sticky="w")
        self.ent_item_name = tk.Entry(add_frame, state='readonly', readonlybackground="#ecf0f1")
        self.ent_item_name.grid(row=1, column=1, columnspan=2, sticky="we", padx=5, pady=5)

        # Quantity Entry and Add to Cart Button
        tk.Label(add_frame, text="Quantity", bg="#ffffff").grid(row=2, column=0, sticky="w")
        self.ent_qty = tk.Entry(add_frame, bg="#f9f9f9")
        self.ent_qty.grid(row=2, column=1, padx=5, pady=5)
        self.btn_add = tk.Button(add_frame, text="🛒 Add to Cart", command=self.add_to_cart,
                                bg="#2ecc71", fg="white", relief="flat", padx=10, font=("Arial", 9, "bold"))
        self.btn_add.grid(row=2, column=2, padx=5)

        # Sales Table (Treeview for Requirement i)
        style = ttk.Style()
        style.configure("Treeview", background="#ffffff", fieldbackground="#ffffff", rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 9, "bold"), background="#bdc3c7")
        
        columns = ("item", "qty", "price", "subtotal")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=8)
        self.tree.heading("item", text="Item")
        self.tree.heading("qty", text="Quantity")
        self.tree.heading("price", text="Price")
        self.tree.heading("subtotal", text="Sub Total")
        
        self.tree.column("item", width=120)
        self.tree.column("qty", width=60, anchor="center")
        self.tree.column("price", width=60, anchor="center")
        self.tree.column("subtotal", width=80, anchor="center")
        self.tree.pack(fill="x", padx=15, pady=10)

        # Summary Section (Totals Display)
        footer_frame = tk.Frame(self.root, bg="#e1e8ed")
        footer_frame.pack(fill="x", padx=15, pady=5)

        # Use StringVars for dynamic label/entry updates
        self.vars = {
            "Taxable Total:": tk.StringVar(value="0.00"),
            "TAX (15%):": tk.StringVar(value="0.00"),
            "Payable Total:": tk.StringVar(value="0.00"),
            "Item#:": tk.StringVar(value="0")
        }

        for i, (lbl_text, var) in enumerate(self.vars.items()):
            label_fg = "#2bc064" if "Payable" in lbl_text else "#2c3e50"
            font_type = ("Arial", 10, "bold") if "Payable" in lbl_text else ("Arial", 10)
            
            tk.Label(footer_frame, text=lbl_text, bg="#e1e8ed", fg="#2c3e50", font=font_type).grid(row=i, column=0, sticky="e", pady=2)
            tk.Entry(footer_frame, textvariable=var, justify="right", state="readonly", 
                     readonlybackground="#ffffff", fg=label_fg, font=font_type).grid(row=i, column=1, padx=10, pady=2)

        # Paid Button (Requirement iii)
        self.btn_paid = tk.Button(self.root, text="💳 Paid", height=2, command=self.paid_action,
                                 bg="#e67e22", fg="white", font=("Arial", 12, "bold"), relief="raised")
        self.btn_paid.pack(fill="x", padx=30, pady=20)

        # Tracker for price of searched item
        self.current_unit_price = 0.0

    # --- ii. Methods for Calculations ---

    def search_item(self):
        """Fetches item name and price from store.py based on code."""
        code = self.ent_code.get()
        item = get_item_by_code(code)
        if item:
            self.ent_item_name.config(state='normal')
            self.ent_item_name.delete(0, tk.END)
            self.ent_item_name.insert(0, item['name'])
            self.ent_item_name.config(state='readonly')
            self.current_unit_price = item['price']
        else:
            messagebox.showerror("Error", "Item not found")

    def add_to_cart(self):
        """Calculates subtotal and adds the item row to the treeview."""
        try:
            qty = int(self.ent_qty.get())
            name = self.ent_item_name.get()
            if not name: 
                messagebox.showwarning("Warning", "Please search for an item first.")
                return
            
            sub_total = calculate_sub_total(self.current_unit_price, qty)
            self.tree.insert("", tk.END, values=(name, qty, self.current_unit_price, sub_total))
            
            # Store subtotal for summary calculations
            self.cart_subtotals.append(sub_total)
            self.update_summary_controls()
        except ValueError:
            messagebox.showwarning("Input Error", "Please enter a valid numeric quantity")

    def update_summary_controls(self):
        """Calculates totals using logic from sales.py and updates the UI."""
        taxable = calculate_grand_total(*self.cart_subtotals)
        tax = calculate_tax(taxable, self.tax_rate)
        payable = calculate_payable_total(taxable, tax)
        
        self.vars["Taxable Total:"].set(f"{taxable:.2f}")
        self.vars["TAX (15%):"].set(f"{tax:.2f}")
        self.vars["Payable Total:"].set(f"{payable:.2f}")
        self.vars["Item#:"].set(str(len(self.cart_subtotals)))

    # --- iii. Paid Button Logic ---

    def paid_action(self):
        """Clears the table, resets calculations, and focuses on code entry."""
        # Clear Treeview rows
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        # Reset internal memory and summary labels
        self.cart_subtotals = []
        for var in self.vars.values():
            var.set("0.00")
        self.vars["Item#:"].set("0")
        
        # Reset input fields
        self.ent_code.delete(0, tk.END)
        self.ent_qty.delete(0, tk.END)
        self.ent_item_name.config(state='normal')
        self.ent_item_name.delete(0, tk.END)
        self.ent_item_name.config(state='readonly')
        
        # Set focus to the Code field for the next customer
        self.ent_code.focus_set()

if __name__ == "__main__":
    root = tk.Tk()
    app = POSApp(root)
    root.mainloop()