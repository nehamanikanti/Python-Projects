import tkinter as tk
from tkinter import messagebox

expenses = []

def add_expense():
    category = category_entry.get().strip()

    try:
        amount = float(amount_entry.get())

        if not category or amount <= 0:
            raise ValueError

        expenses.append((category, amount))
        show_expenses()

        category_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter valid category and amount")

def show_expenses():
    expense_list.delete(0, tk.END)
    total = 0

    for category, amount in expenses:
        expense_list.insert(
            tk.END, category + " : Rs. " + str(amount)
        )
        total += amount

    total_label.config(text="Total Expenses: Rs. " + str(total))

root = tk.Tk()
root.title("Expense Manager")
root.geometry("450x450")

tk.Label(root, text="Personal Expense Manager",
         font=("Arial", 16, "bold")).pack(pady=15)

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Button(root, text="Add Expense",
          command=add_expense).pack(pady=15)

expense_list = tk.Listbox(root, width=45)
expense_list.pack(pady=10)

total_label = tk.Label(root, text="Total Expenses: Rs. 0",
                       font=("Arial", 12, "bold"))
total_label.pack(pady=15)

root.mainloop()