import tkinter as tk
from tkinter import ttk, messagebox, font

# ---------- Simulated storage ----------
admins_db = []  # Stores dicts with {"username": ..., "password": ...}
employees_db = []  # Stores employee dicts

# ----------- Application Pages -------------

class AdminRegisterPage(tk.Frame):
    def __init__(self, parent, show_login_page):
        super().__init__(parent, bg="#f5f7fa")
        self.show_login_page = show_login_page

        tk.Label(self, text="Admin Registration", font=("Segoe UI", 16, "bold"), bg="#f5f7fa", fg="#175e9b").pack(pady=(20,6))

        form_frame = tk.Frame(self, bg="#f5f7fa")
        form_frame.pack()

        tk.Label(form_frame, text="Username:", font=("Segoe UI", 11), bg="#f5f7fa").grid(row=0, column=0, sticky="e", pady=6)
        self.username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=25)
        self.username_entry.grid(row=0, column=1, pady=6)

        tk.Label(form_frame, text="Password:", font=("Segoe UI", 11), bg="#f5f7fa").grid(row=1, column=0, sticky="e", pady=6)
        self.password_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=25, show="*")
        self.password_entry.grid(row=1, column=1, pady=6)

        tk.Label(form_frame, text="Confirm Password:", font=("Segoe UI", 11), bg="#f5f7fa").grid(row=2, column=0, sticky="e", pady=6)
        self.confirm_password_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=25, show="*")
        self.confirm_password_entry.grid(row=2, column=1, pady=6)

        register_btn = tk.Button(self, text="Register", bg="#4CAF50", fg="white", font=("Segoe UI", 11, "bold"), width=15, command=self.register)
        register_btn.pack(pady=(10,6))

        login_link = tk.Label(self, text="Already have an account? Login here.", fg="#175e9b", bg="#f5f7fa", cursor="hand2")
        login_link.pack()
        login_link.bind("<Button-1>", lambda e: self.show_login_page())

    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        confirm = self.confirm_password_entry.get()

        if not username or not password or not confirm:
            messagebox.showerror("Error", "Please fill in all fields.")
            return
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return
        if any(admin['username'] == username for admin in admins_db):
            messagebox.showerror("Error", "Username already exists.")
            return
        admins_db.append({"username": username, "password": password})
        messagebox.showinfo("Success", "Registration successful! Please login.")
        self.show_login_page()

class AdminLoginPage(tk.Frame):
    def __init__(self, parent, show_register_page, show_employee_page):
        super().__init__(parent, bg="#f5f7fa")
        self.show_register_page = show_register_page
        self.show_employee_page = show_employee_page

        tk.Label(self, text="Admin Login", font=("Segoe UI", 16, "bold"), bg="#f5f7fa", fg="#175e9b").pack(pady=(20,6))

        form_frame = tk.Frame(self, bg="#f5f7fa")
        form_frame.pack()

        tk.Label(form_frame, text="Username:", font=("Segoe UI", 11), bg="#f5f7fa").grid(row=0, column=0, sticky="e", pady=6)
        self.username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=25)
        self.username_entry.grid(row=0, column=1, pady=6)

        tk.Label(form_frame, text="Password:", font=("Segoe UI", 11), bg="#f5f7fa").grid(row=1, column=0, sticky="e", pady=6)
        self.password_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=25, show="*")
        self.password_entry.grid(row=1, column=1, pady=6)

        login_btn = tk.Button(self, text="Login", bg="#175e9b", fg="white", font=("Segoe UI", 11, "bold"), width=15, command=self.login)
        login_btn.pack(pady=(10,6))

        register_link = tk.Label(self, text="Don't have an account? Register here.", fg="#175e9b", bg="#f5f7fa", cursor="hand2")
        register_link.pack()
        register_link.bind("<Button-1>", lambda e: self.show_register_page())

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        if any(admin['username'] == username and admin['password'] == password for admin in admins_db):
            self.show_employee_page()
        else:
            messagebox.showerror("Error", "Invalid Credentials.")

class EmployeeCRUDPage(tk.Frame):
    def __init__(self, parent, show_login_page):
        super().__init__(parent, bg="#f5f7fa")
        self.show_login_page = show_login_page

        tk.Label(self, text="Employee Management", font=("Segoe UI", 16, "bold"), bg="#f5f7fa", fg="#175e9b").pack(pady=(18,8))
        title_label = tk.Label(self, text="Add Employee", font=("Segoe UI", 13), bg="#f5f7fa", anchor="w")
        title_label.pack(fill=tk.X, padx=32)

        main_frame = tk.Frame(self, bg="#fafcff", bd=1, relief=tk.GROOVE, padx=14, pady=10)
        main_frame.pack(padx=30, pady=10, fill=tk.X)

        left = tk.Frame(main_frame, bg="#fafcff")
        right = tk.Frame(main_frame, bg="#fafcff")
        left.grid(row=0, column=0, sticky="nw")
        right.grid(row=0, column=1, sticky="nw", padx=15)

        # Left side fields
        tk.Label(left, text="First Name:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=0, column=0, sticky="e", pady=3)
        self.entry_fname = tk.Entry(left, font=("Segoe UI", 10), width=18)
        self.entry_fname.grid(row=0, column=1, pady=3)

        tk.Label(left, text="Last Name:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=1, column=0, sticky="e", pady=3)
        self.entry_lname = tk.Entry(left, font=("Segoe UI", 10), width=18)
        self.entry_lname.grid(row=1, column=1, pady=3)

        tk.Label(left, text="Email:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=2, column=0, sticky="e", pady=3)
        self.entry_email = tk.Entry(left, font=("Segoe UI", 10), width=40)
        self.entry_email.grid(row=2, column=1, columnspan=2, pady=3)

        tk.Label(left, text="Employee ID:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=3, column=0, sticky="e", pady=3)
        self.entry_empid = tk.Entry(left, font=("Segoe UI", 10), width=18)
        self.entry_empid.grid(row=3, column=1, pady=3)

        tk.Label(left, text="Department:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=4, column=0, sticky="e", pady=3)
        self.dept_var = tk.StringVar()
        self.dept_combo = ttk.Combobox(left, textvariable=self.dept_var, values=["App Deck", "HR", "Finance"], width=25)
        self.dept_combo.grid(row=4, column=1, pady=3)

        # Right side fields
        tk.Label(right, text="Mobile Number:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=0, column=0, sticky="e", pady=3)
        self.entry_mobile = tk.Entry(right, font=("Segoe UI", 10), width=20)
        self.entry_mobile.grid(row=0, column=1, pady=3)

        tk.Label(right, text="CTC:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=1, column=0, sticky="e", pady=3)
        self.entry_ctc = tk.Entry(right, font=("Segoe UI", 10), width=20)
        self.entry_ctc.grid(row=1, column=1, pady=3)

        tk.Label(right, text="Date of Joining:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=2, column=0, sticky="e", pady=3)
        self.entry_doj = tk.Entry(right, font=("Segoe UI", 10), width=20)
        self.entry_doj.grid(row=2, column=1, pady=3)

        tk.Label(right, text="Status:", font=("Segoe UI", 10, "bold"), bg="#fafcff").grid(row=3, column=0, sticky="e", pady=3)
        self.status_var = tk.StringVar(value="Active")
        status_combo = ttk.Combobox(right, textvariable=self.status_var, values=["Active", "Inactive"], width=18)
        status_combo.grid(row=3, column=1, pady=3)

        # Buttons
        action_frame = tk.Frame(self, bg="#fafcff")
        action_frame.pack(padx=40, pady=(10,2), anchor="w")

        tk.Button(action_frame, text="Add", width=12, bg="#4CAF50", fg="white", font=("Segoe UI", 10, "bold"), command=self.add_employee).pack(side="left", padx=5)
        tk.Button(action_frame, text="Update", width=12, bg="#2196F3", fg="white", font=("Segoe UI", 10, "bold"), command=self.update_employee).pack(side="left", padx=5)
        tk.Button(action_frame, text="Delete", width=12, bg="#f44336", fg="white", font=("Segoe UI", 10, "bold"), command=self.delete_employee).pack(side="left", padx=5)
        tk.Button(action_frame, text="Clear", width=12, bg="#757575", fg="white", font=("Segoe UI", 10, "bold"), command=self.clear_form).pack(side="left", padx=5)
        tk.Button(action_frame, text="Logout", width=12, bg="#175e9b", fg="white", font=("Segoe UI", 10, "bold"), command=self.logout).pack(side="left", padx=15)

        # Employee List
        list_frame = tk.Frame(self, bg="#fafcff", bd=0)
        list_frame.pack(padx=30, pady=(5,15), fill=tk.BOTH, expand=True)

        tk.Label(list_frame, text="Employee List", font=("Segoe UI", 11, "bold"), bg="#fafcff", anchor="w").pack(fill=tk.X)

        self.tree = ttk.Treeview(list_frame, columns=("Name", "Email", "Dept", "Mobile", "CTC", "DOJ", "Status"), show="headings", selectmode="browse", height=10)
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, stretch=True, width=120)
        self.tree.pack(fill=tk.BOTH, padx=10, pady=6)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

        self.refresh_list()

    def clear_form(self):
        self.entry_fname.delete(0, tk.END)
        self.entry_lname.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_empid.delete(0, tk.END)
        self.dept_var.set("")
        self.entry_mobile.delete(0, tk.END)
        self.entry_ctc.delete(0, tk.END)
        self.entry_doj.delete(0, tk.END)
        self.status_var.set("Active")
        self.tree.selection_remove(self.tree.selection())

    def add_employee(self):
        emp = {
            "Name": f"{self.entry_fname.get().strip()} {self.entry_lname.get().strip()}",
            "Email": self.entry_email.get().strip(),
            "Dept": self.dept_var.get(),
            "Mobile": self.entry_mobile.get(),
            "CTC": self.entry_ctc.get(),
            "DOJ": self.entry_doj.get(),
            "Status": self.status_var.get()
        }
        if any(not v for v in emp.values()):
            messagebox.showerror("Error", "Please complete all fields.")
            return
        employees_db.append(emp)
        self.refresh_list()
        self.clear_form()
        messagebox.showinfo("Success", "Employee added!")

    def update_employee(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select an employee to update.")
            return
        idx = int(selected[0])
        emp = employees_db[idx]
        emp["Name"] = f"{self.entry_fname.get().strip()} {self.entry_lname.get().strip()}"
        emp["Email"] = self.entry_email.get().strip()
        emp["Dept"] = self.dept_var.get()
        emp["Mobile"] = self.entry_mobile.get()
        emp["CTC"] = self.entry_ctc.get()
        emp["DOJ"] = self.entry_doj.get()
        emp["Status"] = self.status_var.get()
        self.refresh_list()
        self.clear_form()
        messagebox.showinfo("Success", "Employee updated!")

    def delete_employee(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select an employee to delete.")
            return
        idx = int(selected[0])
        del employees_db[idx]
        self.refresh_list()
        self.clear_form()
        messagebox.showinfo("Success", "Employee deleted!")

    def on_select(self, event):
        selection = self.tree.selection()
        if not selection: return
        idx = int(selection)
        emp = employees_db[idx]
        name_parts = emp["Name"].split(" ", 1)
        self.entry_fname.delete(0, tk.END)
        self.entry_fname.insert(0, name_parts if name_parts else "")
        self.entry_lname.delete(0, tk.END)
        self.entry_lname.insert(0, name_parts[1] if len(name_parts) > 1 else "")
        self.entry_email.delete(0, tk.END)
        self.entry_email.insert(0, emp["Email"])
        self.dept_var.set(emp["Dept"])
        self.entry_mobile.delete(0, tk.END)
        self.entry_mobile.insert(0, emp["Mobile"])
        self.entry_ctc.delete(0, tk.END)
        self.entry_ctc.insert(0, emp["CTC"])
        self.entry_doj.delete(0, tk.END)
        self.entry_doj.insert(0, emp["DOJ"])
        self.status_var.set(emp["Status"])

    def refresh_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, emp in enumerate(employees_db):
            self.tree.insert('', 'end', iid=str(idx), values=(
                emp["Name"], emp["Email"], emp["Dept"], emp["Mobile"], emp["CTC"], emp["DOJ"], emp["Status"]
            ))

    def logout(self):
        self.clear_form()
        self.show_login_page()

# ---------- Main Application ----------

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Employee Management System")
        self.geometry("980x700")
        self.configure(bg="#f5f7fa")
        self.resizable(False, False)

        self.register_page = AdminRegisterPage(self, self.show_login_page)
        self.login_page = AdminLoginPage(self, self.show_register_page, self.show_employee_page)
        self.emp_page = EmployeeCRUDPage(self, self.show_login_page)

        self.register_page.pack_forget()
        self.emp_page.pack_forget()
        self.login_page.pack(fill=tk.BOTH, expand=True)

    def show_register_page(self):
        self.login_page.pack_forget()
        self.emp_page.pack_forget()
        self.register_page.pack(fill=tk.BOTH, expand=True)

    def show_login_page(self):
        self.register_page.pack_forget()
        self.emp_page.pack_forget()
        self.login_page.pack(fill=tk.BOTH, expand=True)

    def show_employee_page(self):
        self.register_page.pack_forget()
        self.login_page.pack_forget()
        self.emp_page.pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
