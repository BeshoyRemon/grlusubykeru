import tkinter as tk
from tkinter import messagebox

class RestaurantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Order Management")
        self.root.geometry("700x500")
        self.root.config(bg="#f9f9f9")

        self.menu_items = {
            "Burger": 15.0,
            "Pizza": 25.0,
            "Pasta": 20.0,
            "Sandwich": 10.0,
            "Coffee": 8.0,
            "Juice": 7.0
        }

        self.order = {}
        self.create_widgets()

    def create_widgets(self):
        # Title
        tk.Label(self.root, text="🍴 Restaurant Order Management System 🍴",
                 font=("Helvetica", 16, "bold"), bg="#f9f9f9").pack(pady=10)

        # Menu Frame
        menu_frame = tk.Frame(self.root, bg="#f9f9f9")
        menu_frame.pack(pady=10)

        tk.Label(menu_frame, text="Item", font=("Helvetica", 12, "bold"), width=20, anchor="w", bg="#f9f9f9").grid(row=0, column=0)
        tk.Label(menu_frame, text="Price (AED)", font=("Helvetica", 12, "bold"), width=12, anchor="w", bg="#f9f9f9").grid(row=0, column=1)
        tk.Label(menu_frame, text="Quantity", font=("Helvetica", 12, "bold"), width=10, bg="#f9f9f9").grid(row=0, column=2)

        self.quantity_entries = {}
        r = 1
        for item, price in self.menu_items.items():
            tk.Label(menu_frame, text=item, font=("Helvetica", 11), width=20, anchor="w", bg="#f9f9f9").grid(row=r, column=0)
            tk.Label(menu_frame, text=f"{price:.2f}", font=("Helvetica", 11), width=12, anchor="w", bg="#f9f9f9").grid(row=r, column=1)
            entry = tk.Entry(menu_frame, width=5, justify="center")
            entry.grid(row=r, column=2)
            self.quantity_entries[item] = entry
            r += 1

        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#f9f9f9")
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="Add to Order", command=self.add_to_order, bg="#4CAF50", fg="white", width=15).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="View Bill", command=self.view_bill, bg="#2196F3", fg="white", width=15).grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Reset", command=self.reset_order, bg="#f44336", fg="white", width=15).grid(row=0, column=2, padx=10)

        # Bill Display
        self.bill_text = tk.Text(self.root, width=70, height=10, state="disabled", wrap="word")
        self.bill_text.pack(pady=10)

    def add_to_order(self):
        for item, entry in self.quantity_entries.items():
            qty = entry.get()
            if qty.isdigit():
                qty = int(qty)
                if qty > 0:
                    self.order[item] = self.order.get(item, 0) + qty
                    entry.delete(0, tk.END)
        messagebox.showinfo("Success", "Items added to order!")

    def view_bill(self):
        if not self.order:
            messagebox.showwarning("Empty Order", "No items in your order!")
            return

        total = 0
        self.bill_text.config(state="normal")
        self.bill_text.delete(1.0, tk.END)
        self.bill_text.insert(tk.END, "======= CUSTOMER BILL =======\n\n")
        self.bill_text.insert(tk.END, f"{'Item':<20}{'Qty':<10}{'Price':<10}{'Total':<10}\n")
        self.bill_text.insert(tk.END, "-"*45 + "\n")

        for item, qty in self.order.items():
            price = self.menu_items[item]
            line_total = qty * price
            total += line_total
            self.bill_text.insert(tk.END, f"{item:<20}{qty:<10}{price:<10}{line_total:<10.2f}\n")

        self.bill_text.insert(tk.END, "\n-----------------------------\n")
        self.bill_text.insert(tk.END, f"Grand Total: AED {total:.2f}\n")
        self.bill_text.insert(tk.END, "=============================\n")
        self.bill_text.config(state="disabled")

    def reset_order(self):
        self.order.clear()
        for entry in self.quantity_entries.values():
            entry.delete(0, tk.END)
        self.bill_text.config(state="normal")
        self.bill_text.delete(1.0, tk.END)
        self.bill_text.config(state="disabled")
        messagebox.showinfo("Reset", "Order has been cleared!")

# Run the app
root = tk.Tk()
app = RestaurantApp(root)
root.mainloop()