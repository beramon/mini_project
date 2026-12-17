"""Student Management System - Tkinter interface."""
import re
import tkinter as tk
from tkinter import messagebox, ttk

import mysql.connector

import db

YEAR_LEVELS = ["1", "2", "3", "4"]
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x500")
        self.root.minsize(900, 450)

        self.selected_id = None
        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.major_var = tk.StringVar()
        self.year_var = tk.StringVar()
        self.search_var = tk.StringVar()

        self.build_ui()
        self.load_students()

    # ---------------- Interface ----------------
    def build_ui(self):
        title = tk.Label(self.root, text="Student Management System",
                         font=("Arial", 20, "bold"), bg="#1F4E79", fg="white", pady=10)
        title.pack(fill="x")

        main = tk.Frame(self.root, padx=10, pady=10)
        main.pack(fill="both", expand=True)

        # ----- Left side: form -----
        form = tk.LabelFrame(main, text="Student Information", font=("Arial", 12, "bold"),
                             padx=10, pady=10)
        form.pack(side="left", fill="y", padx=(0, 10))

        tk.Label(form, text="Full Name:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=6)
        tk.Entry(form, textvariable=self.name_var, width=28, font=("Arial", 11)).grid(row=0, column=1, pady=6)

        tk.Label(form, text="Email:", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=6)
        tk.Entry(form, textvariable=self.email_var, width=28, font=("Arial", 11)).grid(row=1, column=1, pady=6)

        tk.Label(form, text="Major:", font=("Arial", 11)).grid(row=2, column=0, sticky="w", pady=6)
        tk.Entry(form, textvariable=self.major_var, width=28, font=("Arial", 11)).grid(row=2, column=1, pady=6)

        tk.Label(form, text="Year Level:", font=("Arial", 11)).grid(row=3, column=0, sticky="w", pady=6)
        ttk.Combobox(form, textvariable=self.year_var, values=YEAR_LEVELS, state="readonly",
                     width=26, font=("Arial", 11)).grid(row=3, column=1, pady=6)

        buttons = tk.Frame(form, pady=15)
        buttons.grid(row=4, column=0, columnspan=2)
        btn = {"width": 10, "font": ("Arial", 11, "bold"), "fg": "white", "pady": 4}
        tk.Button(buttons, text="Add", bg="#2E7D32", command=self.add_student, **btn).grid(row=0, column=0, padx=4, pady=4)
        tk.Button(buttons, text="Update", bg="#1565C0", command=self.update_student, **btn).grid(row=0, column=1, padx=4, pady=4)
        tk.Button(buttons, text="Delete", bg="#C62828", command=self.delete_student, **btn).grid(row=1, column=0, padx=4, pady=4)
        tk.Button(buttons, text="Clear", bg="#616161", command=self.clear_form, **btn).grid(row=1, column=1, padx=4, pady=4)

        # ----- Right side: list of students -----
        right = tk.LabelFrame(main, text="Registered Students", font=("Arial", 12, "bold"),
                              padx=10, pady=10)
        right.pack(side="left", fill="both", expand=True)

        search_bar = tk.Frame(right)
        search_bar.pack(fill="x", pady=(0, 8))
        tk.Label(search_bar, text="Search:", font=("Arial", 11)).pack(side="left")
        search_entry = tk.Entry(search_bar, textvariable=self.search_var, font=("Arial", 11))
        search_entry.pack(side="left", fill="x", expand=True, padx=6)
        search_entry.bind("<Return>", lambda e: self.search_students())
        tk.Button(search_bar, text="Search", command=self.search_students).pack(side="left", padx=2)
        tk.Button(search_bar, text="Show All", command=self.show_all).pack(side="left", padx=2)

        columns = ("id", "name", "email", "major", "year")
        self.table = ttk.Treeview(right, columns=columns, show="headings", selectmode="browse")
        headings = {"id": ("Student ID", 80), "name": ("Full Name", 160), "email": ("Email", 200),
                    "major": ("Major", 150), "year": ("Year Level", 80)}
        for col, (text, width) in headings.items():
            self.table.heading(col, text=text)
            self.table.column(col, width=width, anchor="center" if col in ("id", "year") else "w")

        scroll = ttk.Scrollbar(right, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self.on_select)

        self.status = tk.Label(self.root, text="", anchor="w", padx=10, font=("Arial", 10))
        self.status.pack(fill="x", side="bottom")

    # ---------------- Helpers ----------------
    def fill_table(self, rows):
        self.table.delete(*self.table.get_children())
        for row in rows:
            self.table.insert("", "end", values=row)
        self.status.config(text=f"{len(rows)} student(s) shown")

    def load_students(self):
        try:
            self.fill_table(db.get_all_students())
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error",
                                 f"Could not connect to MySQL.\nCheck your .env settings.\n\n{err}")

    def get_form_data(self):
        name = self.name_var.get().strip()
        email = self.email_var.get().strip()
        major = self.major_var.get().strip()
        year = self.year_var.get().strip()
        if not (name and email and major and year):
            messagebox.showwarning("Missing Data", "Please fill in all fields.")
            return None
        if not EMAIL_PATTERN.match(email):
            messagebox.showwarning("Invalid Email", "Please enter a valid email address.")
            return None
        return name, email, major, int(year)

    def clear_form(self):
        self.selected_id = None
        for var in (self.name_var, self.email_var, self.major_var, self.year_var):
            var.set("")
        for item in self.table.selection():
            self.table.selection_remove(item)

    def on_select(self, _event):
        selection = self.table.selection()
        if not selection:
            return
        student_id, name, email, major, year = self.table.item(selection[0], "values")
        self.selected_id = int(student_id)
        self.name_var.set(name)
        self.email_var.set(email)
        self.major_var.set(major)
        self.year_var.set(year)

    # ---------------- CRUD actions ----------------
    def add_student(self):
        data = self.get_form_data()
        if not data:
            return
        try:
            new_id = db.add_student(*data)
            messagebox.showinfo("Success", f"Student added with ID {new_id}.")
            self.clear_form()
            self.load_students()
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "A student with this email already exists.")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def update_student(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a student from the list first.")
            return
        data = self.get_form_data()
        if not data:
            return
        try:
            db.update_student(self.selected_id, *data)
            messagebox.showinfo("Success", "Student information updated.")
            self.clear_form()
            self.load_students()
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "A student with this email already exists.")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def delete_student(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a student from the list first.")
            return
        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this student?"):
            return
        try:
            db.delete_student(self.selected_id)
            messagebox.showinfo("Success", "Student deleted.")
            self.clear_form()
            self.load_students()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def search_students(self):
        keyword = self.search_var.get().strip()
        if not keyword:
            self.show_all()
            return
        try:
            self.fill_table(db.search_students(keyword))
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def show_all(self):
        self.search_var.set("")
        self.load_students()


if __name__ == "__main__":
    root = tk.Tk()
    StudentApp(root)
    root.mainloop()
