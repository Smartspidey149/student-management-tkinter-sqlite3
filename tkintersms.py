import tkinter as tk
import sqlite3
from tkinter import messagebox

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    grade INTEGER
)
""")

def add_button():
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()

    cursor.execute("""
    INSERT INTO students(name, age, grade)
    VALUES(?,?,?)
    """, (name, age, grade)
                   )
    conn.commit()

    print(name)
    print(age)
    print(grade)

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success",
        "Student added successfully!"
    )


def view_button():
    cursor.execute("""
    SELECT * FROM students
    """)
    rows = cursor.fetchall()
    student_listbox.delete(0, tk.END)
    for row in rows:
        student_listbox.insert(
            tk.END,
            f"{row[0]} | {row[1]} | {row[2]} | {row[3]}"
        )


def del_button():
    selected_line = student_listbox.get(student_listbox.curselection())
    parts = selected_line.split("|")
    student_id = parts[0]
    cursor.execute("""
    DELETE FROM students WHERE id = ?
    """, (student_id,))
    conn.commit()



root = tk.Tk()


root.title("Student Management System")


root.geometry("500x400")

left_frame = tk.Frame(root)
left_frame.pack(side="left", padx=20)

right_frame = tk.Frame(root)
right_frame.pack(side="right", padx=20)


title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 18)
)
title.pack()


name_label = tk.Label(left_frame, text="Name")
name_label.pack()
name_entry = tk.Entry(left_frame)
name_entry.pack()


age_label = tk.Label(left_frame, text="Age")
age_label.pack()
age_entry = tk.Entry(left_frame)
age_entry.pack()

grade_label = tk.Label(left_frame, text="Grade")
grade_label.pack()
grade_entry = tk.Entry(left_frame)
grade_entry.pack()

add_btn = tk.Button(left_frame, text="Add student", command=add_button)
add_btn.pack(pady=10)

view_btn = tk.Button(left_frame, text="View Students", command=view_button)
view_btn.pack(pady=10)

del_btn = tk.Button(left_frame, text="Delete Students", command=del_button)
del_btn.pack(pady=10)




student_listbox = tk.Listbox(
    right_frame,
    width=50,
    height=10
)

student_listbox.pack(pady=10)



root.mainloop()