import tkinter as tk
from tkinter import ttk, messagebox
from store import register_item, get_all_items, get_item_by_code
from sales import calculate_sub_total, calculate_grand_total, calculate_tax, calculate_payable_total

# --- Store GUI ---
def store_window():
    win = tk.Toplevel()
    win.title("Store Menu")

    # Register Item Frame
    frame = ttk.LabelFrame(win, text="Register Item")
    frame.pack(fill="x", padx=10, pady=10)

    tk.Label(frame, text="Code").grid(row=0, column=0)
    tk.Label(frame, text="Name").grid(row=1, column=0)
    tk.Label(frame, text="Price").grid(row=2, column=0)

    code_entry = tk.Entry(frame)
    name_entry = tk.Entry(frame)
    price_entry = tk.Entry(frame)

    code_entry.grid(row=0, column=1)
    name_entry.grid(row=1, column=1)
    price_entry.grid(row=2, column=1)

    def save_item():
        code = code_entry.get()
        name = name_entry.get()
        try:
            price = float(price_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Price must be a number")
            return
        if register_item(code, name, price):
            messagebox.showinfo("Success", "Item registered successfully")
        else:
            messagebox.showerror("Error", "Failed to register item")

    ttk.Button(frame, text="Register", command=save_item).grid(row=3, columnspan=2, pady=5)

    # View Items
    def view_items():
        items = get_all_items()
        text.delete("1.0", tk.END)
        if items:
            for item in items:
                text.insert(tk.END, f"{item['code']} - {item['name']} - {item['price']}\n")
        else:
            text.insert(tk.END, "No items found.\n")

    ttk.Button(win, text="View All Items", command=view_items).pack(pady=5)
    text = tk.Text(win, height=10, width=40)
    text.pack(padx=10, pady=10)

# --- Sales GUI ---
def sales_window():
    win = tk.Toplevel()
    win.title("Sales Menu")

    order_list = []
    sub_totals = []
    tax_rate = 0.15

    frame = ttk.LabelFrame(win, text="Sell Item")
    frame.pack(fill="x", padx=10, pady=10)

    tk.Label(frame, text="Code").grid(row=0, column=0)
    tk.Label(frame, text="Quantity").grid(row=1, column=0)

    code_entry = tk.Entry(frame)
    qty_entry = tk.Entry(frame)

    code_entry.grid(row=0, column=1)
    qty_entry.grid(row=1, column=1)

    summary = tk.Text(win, height=12, width=50)
    summary.pack(padx=10, pady=10)

    def sell_item():
        code = code_entry.get()
        try:
            quantity = int(qty_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Quantity must be an integer")
            return

        item = get_item_by_code(code)
        if item:
            sub_total = calculate_sub_total(item['price'], quantity)
            order = {
                'item': item['name'],
                'price': item['price'],
                'quantity': quantity,
                'sub_total': sub_total
            }
            order_list.append(order)
            sub_totals.append(sub_total)

            grand_total = calculate_grand_total(*sub_totals)
            tax = calculate_tax(grand_total, tax_rate)
            payable_total = calculate_payable_total(grand_total, tax)

            summary.delete("1.0", tk.END)
            summary.insert(tk.END, "Item\tPrice\tQty\tSub Total\n")
            summary.insert(tk.END, "-"*40 + "\n")
            for order in order_list:
                summary.insert(tk.END, f"{order['item']}\t{order['price']}\t{order['quantity']}\t{order['sub_total']}\n")
            summary.insert(tk.END, "-"*40 + "\n")
            summary.insert(tk.END, f"Grand Total: {grand_total}\n")
            summary.insert(tk.END, f"Tax: {tax}\n")
            summary.insert(tk.END, f"Payable Total: {payable_total}\n")
        else:
            messagebox.showerror("Error", "Item not found")

    ttk.Button(frame, text="Sell", command=sell_item).grid(row=2, columnspan=2, pady=5)

# --- Main Window ---
root = tk.Tk()
root.title("POS System")

ttk.Button(root, text="Store Menu", command=store_window).pack(pady=10)
ttk.Button(root, text="Sales Menu", command=sales_window).pack(pady=10)
ttk.Button(root, text="Exit", command=root.destroy).pack(pady=10)

root.mainloop()
