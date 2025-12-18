import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime

# -----------------------
# QUESTIONS DATA
# -----------------------
questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["1", "2", "3", "4"],
        "answer": 3
    },
    {
        "question": "Capital of India?",
        "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"],
        "answer": 1
    },
    {
        "question": "Which language is used for web?",
        "options": ["Python", "HTML", "Java", "C"],
        "answer": 1
    },
    {
        "question": "Which one is loop?",
        "options": ["if", "for", "print", "int"],
        "answer": 1
    },
    {
        "question": "Which symbol for comment in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": 1
    }
]

# -----------------------
# GLOBAL VARIABLES
# -----------------------
current_q = 0
score = 0
user_answers = []
username = ""

# -----------------------
# MAIN WINDOW
# -----------------------
root = tk.Tk()
root.title("Quiz Test")
root.geometry("700x500")
root.configure(bg="#1f2933")

# -----------------------
# CENTER FRAME
# -----------------------
main_frame = tk.Frame(root, bg="#111827", padx=30, pady=30)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# -----------------------
# LOGIN PAGE
# -----------------------
def login_page():
    global entry_username, entry_email, entry_password

    clear_frame()

    tk.Label(main_frame, text="Quiz Test",
             font=("Arial", 24, "bold"),
             fg="#f472b6",
             bg="#111827").grid(row=0, column=0, columnspan=2, pady=20)

    tk.Label(main_frame, text="Username",
             fg="white", bg="#111827").grid(row=1, column=0, sticky="e", pady=10)
    entry_username = tk.Entry(main_frame, width=30)
    entry_username.grid(row=1, column=1)

    tk.Label(main_frame, text="Email",
             fg="white", bg="#111827").grid(row=2, column=0, sticky="e", pady=10)
    entry_email = tk.Entry(main_frame, width=30)
    entry_email.grid(row=2, column=1)

    tk.Label(main_frame, text="Password",
             fg="white", bg="#111827").grid(row=3, column=0, sticky="e", pady=10)
    entry_password = tk.Entry(main_frame, width=30, show="*")
    entry_password.grid(row=3, column=1)

    tk.Button(main_frame, text="Start Quiz",
              bg="#f472b6", width=18,
              command=check_login).grid(row=4, column=0, columnspan=2, pady=20)

#def check_login():
'''
    global username
    username = entry_username.get()

    if entry_username.get() == "" or entry_email.get() == "" or entry_password.get() == "":
        messagebox.showerror("Error", "All fields required")
        return'''
'''def check_login():
    global username

    username = entry_username.get()
    email = entry_email.get()
    password = entry_password.get()

    # Empty field check
    if username == "" or email == "" or password == "":
        messagebox.showerror("Error", "username must be atleast 3 letters")
        return
    
    #username length check
    if len(username)<3:
        messagebox.showerror("Error", "Invalid Email or Password")

    #email validation    
    if len(email)<8 or "@" not in email or "." not in email:
        messagebox.showerror("Error", "enter a email correct")

    #password validation
    #if len(password)<8 or "$@_#!" not in email or "." not in email: 
        #messagebox.showerror("Error", "epassword should be include special charcters also")
   


    # Email & password check
    #if email != "@gmail.com" or password != "@$#_!":
        #messagebox.showerror("Error", "Invalid Email or Password")
        return

    # If everything is correct
    quiz_page()'''
def check_login():
    global username

    username = entry_username.get()
    email = entry_email.get()
    password = entry_password.get()

    # Empty field check
    if username == "" or email == "" or password == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    # Username validation
    if len(username) < 3:
        messagebox.showerror("Error", "Username must be at least 3 characters")
        return

    # Email validation
    if len(email) < 8 or "@" not in email or "." not in email:
        messagebox.showerror("Error", "Enter a valid Email ID")
        return

    # Password validation
    has_letter = False
    has_special = False

    for ch in password:
        if ch.isalpha():
            has_letter = True
        if not ch.isalnum():   # special character
            has_special = True

    if len(password) < 6 or not has_letter or not has_special:
        messagebox.showerror(
            "Error",
            "Password must contain letters and special characters"
        )
        return

    # Email & password check (demo credentials)
    '''if email != "test@gmail.com" or password != "Ab@123":
        messagebox.showerror("Error", "Invalid Email or Password")
        return'''

    quiz_page()

# -----------------------
# QUIZ PAGE
# -----------------------
def quiz_page():
    global var
    clear_frame()

    question = questions[current_q]

    tk.Label(main_frame, text=f"Question {current_q+1}/5",
             fg="#93c5fd", bg="#111827",
             font=("Arial", 14)).pack(anchor="w")

    tk.Label(main_frame, text=question["question"],
             fg="white", bg="#111827",
             font=("Arial", 16)).pack(pady=15)

    var = tk.IntVar(value=-1)

    for i, opt in enumerate(question["options"]):
        tk.Radiobutton(main_frame, text=opt,
                       variable=var, value=i,
                       bg="#111827", fg="white",
                       selectcolor="#111827",
                       font=("Arial", 12)).pack(anchor="w", pady=5)

    tk.Button(main_frame, text="Submit",
              bg="#22c55e", width=12,
              command=check_answer).pack(pady=15)

# -----------------------
# CHECK ANSWER
# -----------------------
def check_answer():
    global score, current_q

    selected = var.get()
    correct = questions[current_q]["answer"]

    if selected == correct:
        score += 1

    current_q += 1

    if current_q < len(questions):
        quiz_page()
    else:
        result_page()

# -----------------------
# RESULT PAGE
# -----------------------
def result_page():
    clear_frame()

    percentage = (score / 5) * 100

    if score == 5:
        msg = "Excellent 🌟"
    elif score == 4:
        msg = "Very Good 👍"
    elif score == 3:
        msg = "Not Bad 🙂"
    else:
        msg = "Oops! Try Better 😢"

    tk.Label(main_frame, text="Result",
             font=("Arial", 24, "bold"),
             fg="#f472b6", bg="#111827").pack(pady=10)

    tk.Label(main_frame, text=f"Name: {username}",
             fg="white", bg="#111827",
             font=("Arial", 14)).pack(pady=5)

    tk.Label(main_frame, text=f"Score: {score}/5",
             fg="#22c55e", bg="#111827",
             font=("Arial", 14)).pack(pady=5)

    tk.Label(main_frame, text=f"Percentage: {percentage}%",
             fg="#93c5fd", bg="#111827",
             font=("Arial", 14)).pack(pady=5)

    tk.Label(main_frame, text=msg,
             fg="#facc15", bg="#111827",
             font=("Arial", 16, "bold")).pack(pady=15)

    save_result(percentage)

    tk.Button(main_frame, text="Restart",
              bg="#38bdf8", width=12,
              command=restart_quiz).pack(pady=5)

    tk.Button(main_frame, text="Close",
              bg="#ef4444", width=12,
              command=root.destroy).pack(pady=5)

# -----------------------
# SAVE TO JSON
# -----------------------
def save_result(percentage):
    data = {
        "name": username,
        "score": score,
        "percentage": percentage,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    try:
        with open("quiz_results.json", "r") as file:
            results = json.load(file)
    except:
        results = []

    results.append(data)

    with open("quiz_results.json", "w") as file:
        json.dump(results, file, indent=4)

# -----------------------
# UTILITIES
# -----------------------
def restart_quiz():
    global current_q, score
    current_q = 0
    score = 0
    login_page()

def clear_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()

# -----------------------
# START APP
# -----------------------
login_page()
root.mainloop()
    