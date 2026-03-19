import tkinter as tk
from tkinter import messagebox
import mysql.connector

# -------- DATABASE CONNECTION --------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="suchi123",
        database="invigilation"
    )
    cursor = db.cursor()
    print("Connected to database")
except mysql.connector.Error as err:
    print("Database Error:", err)

# -------- LOGIN FUNCTION --------
def login():
    username = entry_user.get()
    password = entry_pass.get()

    try:
        query = "SELECT username, cgpa FROM users WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()

        if result:
            messagebox.showinfo("Success", "Login Successful")
            open_dashboard(result[0], result[1])
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    except:
        messagebox.showerror("Error", "Database not connected")

# -------- DASHBOARD --------
def open_dashboard(username, cgpa):
    root.destroy()

    dash = tk.Tk()
    dash.title("GIET Student Dashboard")
    dash.geometry("400x300")
    dash.configure(bg="white")

    # Heading
    tk.Label(dash, text="GIET University", font=("Arial", 18, "bold"), bg="white", fg="blue").pack(pady=10)

    tk.Label(dash, text=f"Welcome, {username}", font=("Arial", 14), bg="white").pack(pady=10)

    # CGPA Display
    tk.Label(dash, text="Your CGPA", font=("Arial", 12), bg="white").pack(pady=5)
    tk.Label(dash, text=str(cgpa), font=("Arial", 20, "bold"), fg="green", bg="white").pack(pady=10)

    dash.mainloop()

# -------- LOGIN GUI --------
root = tk.Tk()
root.title("GIET Student Login")
root.geometry("350x250")
root.configure(bg="lightblue")

tk.Label(root, text="GIET Login", font=("Arial", 18, "bold"), bg="lightblue").pack(pady=10)

tk.Label(root, text="Username", bg="lightblue").pack()
entry_user = tk.Entry(root)
entry_user.pack(pady=5)

tk.Label(root, text="Password", bg="lightblue").pack()
entry_pass = tk.Entry(root, show="*")
entry_pass.pack(pady=5)

tk.Button(root, text="Login", command=login).pack(pady=20)

root.mainloop()