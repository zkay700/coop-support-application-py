import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

applications = {}
reports = {}
evaluations = {}

DEADLINE = datetime(2026, 6, 1)

users = {
    "admin": {"password": "123", "role": "coordinator"},
    "student": {"password": "123", "role": "student"},
    "employer": {"password": "123", "role": "employer"}
}


def show_login():
    login_window = tk.Tk()
    login_window.title("Login")
    login_window.geometry("350x300")

    frame = ttk.Frame(login_window, padding=20)
    frame.pack(expand=True)

    ttk.Label(frame, text="Username").grid(row=0, column=0, pady=5)
    username_entry = ttk.Entry(frame)
    username_entry.grid(row=0, column=1)

    ttk.Label(frame, text="Password").grid(row=1, column=0, pady=5)
    password_entry = ttk.Entry(frame, show="*")
    password_entry.grid(row=1, column=1)

    ttk.Label(frame, text="Role").grid(row=2, column=0, pady=5)
    role_entry = ttk.Entry(frame)
    role_entry.grid(row=2, column=1)

    def login():
        username = username_entry.get()
        password = password_entry.get()
        role = role_entry.get().lower()

        if username in users and users[username]["password"] == password and users[username]["role"] == role:
            login_window.destroy()
            open_main_app(role)
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

    ttk.Button(frame, text="Login", command=login).grid(row=3, columnspan=2, pady=15)

    login_window.mainloop()



def open_main_app(role):

    root = tk.Tk()
    root.title("Co-op Management System")
    root.geometry("1000x650")

    style = ttk.Style()
    style.theme_use("clam")

   
    header = tk.Label(
        root,
        text=f"Co-op System Dashboard ({role.upper()})",
        font=("Helvetica", 18, "bold"),
        bg="#2c3e50",
        fg="white",
        pady=10
    )
    header.pack(fill="x")

  
    def logout():
        root.destroy()
        show_login()

    ttk.Button(root, text="Logout", command=logout).pack(anchor="ne", padx=10, pady=5)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)


    dashboard_tab = ttk.Frame(notebook)
    app_tab = ttk.Frame(notebook)
    actions_tab = ttk.Frame(notebook)
    report_tab = ttk.Frame(notebook)
    eval_tab = ttk.Frame(notebook)
    search_tab = ttk.Frame(notebook)

    notebook.add(dashboard_tab, text="Dashboard")
    notebook.add(app_tab, text="Applications")
    notebook.add(actions_tab, text="Actions")
    notebook.add(report_tab, text="Reports")
    notebook.add(eval_tab, text="Evaluations")
    notebook.add(search_tab, text="Search")

    if role == "student":
        notebook.tab(actions_tab, state="disabled")
        notebook.tab(report_tab, state="disabled")
        notebook.tab(eval_tab, state="disabled")
        notebook.tab(search_tab, state="disabled")

    
    stats_label = tk.Label(dashboard_tab, text="Stats will appear here", font=("Arial", 12))
    stats_label.pack(pady=20)

    def display_stats():
        total = len(applications)
        accepted = sum(1 for a in applications.values() if a["status"] == "Accepted")
        rejected = sum(1 for a in applications.values() if a["status"] == "Rejected")
        reports_count = len(reports)

        rate = (accepted / total * 100) if total else 0

        stats_label.config(
            text=f"Total: {total} | Accepted: {accepted} | Rejected: {rejected} | Reports: {reports_count} | Acceptance Rate: {rate:.2f}%"
        )

    ttk.Button(dashboard_tab, text="Refresh Stats", command=display_stats).pack(pady=10)

    
    form = ttk.LabelFrame(app_tab, text="Submit Application")
    form.pack(fill="x", padx=20, pady=20)

    ttk.Label(form, text="Name").grid(row=0, column=0, padx=5, pady=5)
    name_entry = ttk.Entry(form)
    name_entry.grid(row=0, column=1)

    ttk.Label(form, text="Student ID").grid(row=1, column=0)
    id_entry = ttk.Entry(form)
    id_entry.grid(row=1, column=1)

    ttk.Label(form, text="Email").grid(row=2, column=0)
    email_entry = ttk.Entry(form)
    email_entry.grid(row=2, column=1)

    def submit_application():
        if datetime.now() > DEADLINE:
            messagebox.showerror("Error", "Deadline passed")
            return

        sid = id_entry.get()

        applications[sid] = {
            "name": name_entry.get(),
            "email": email_entry.get(),
            "status": "Pending"
        }

        messagebox.showinfo("Success", "Application submitted")

    ttk.Button(form, text="Submit Application", command=submit_application).grid(row=3, columnspan=2, pady=10)

    
    action_frame = ttk.LabelFrame(actions_tab, text="Manage Applications")
    action_frame.pack(fill="both", padx=20, pady=20)

    ttk.Label(action_frame, text="Student ID").grid(row=0, column=0, padx=5, pady=5)
    action_id = ttk.Entry(action_frame)
    action_id.grid(row=0, column=1)

    ttk.Label(action_frame, text="Decision (Accept/Reject)").grid(row=1, column=0)
    decision_entry = ttk.Entry(action_frame)
    decision_entry.grid(row=1, column=1)

    def update_status():
        sid = action_id.get()
        decision = decision_entry.get().lower()

        if sid not in applications:
            messagebox.showerror("Error", "Student not found")
            return

        if decision in ["accept", "a"]:
            applications[sid]["status"] = "Accepted"
        elif decision in ["reject", "r"]:
            applications[sid]["status"] = "Rejected"
        else:
            messagebox.showerror("Error", "Invalid input")
            return

        messagebox.showinfo("Success", "Status updated")

    ttk.Button(action_frame, text="Update Status", command=update_status).grid(row=2, columnspan=2, pady=10)

    columns = ("ID", "Name", "Email", "Status")
    tree = ttk.Treeview(action_frame, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150)

    tree.grid(row=3, columnspan=2, pady=10)

    def refresh_table():
        for row in tree.get_children():
            tree.delete(row)

        for sid, data in applications.items():
            tree.insert("", "end", values=(sid, data["name"], data["email"], data["status"]))

    ttk.Button(action_frame, text="Refresh List", command=refresh_table).grid(row=4, columnspan=2)

    
    report_frame = ttk.LabelFrame(report_tab, text="Submit Report")
    report_frame.pack(fill="x", padx=20, pady=20)

    ttk.Label(report_frame, text="Student ID").grid(row=0, column=0)
    report_id = ttk.Entry(report_frame)
    report_id.grid(row=0, column=1)

    ttk.Label(report_frame, text="Report File").grid(row=1, column=0)
    report_file = ttk.Entry(report_frame)
    report_file.grid(row=1, column=1)

    def submit_report():
        sid = report_id.get()
        reports[sid] = {"file": report_file.get(), "date": datetime.now()}
        messagebox.showinfo("Success", "Report submitted")

    ttk.Button(report_frame, text="Submit Report", command=submit_report).grid(row=2, columnspan=2, pady=10)

    
    eval_frame = ttk.LabelFrame(eval_tab, text="Submit Evaluation")
    eval_frame.pack(fill="x", padx=20, pady=20)

    ttk.Label(eval_frame, text="Student ID").grid(row=0, column=0)
    eval_id = ttk.Entry(eval_frame)
    eval_id.grid(row=0, column=1)

    ttk.Label(eval_frame, text="Comment").grid(row=1, column=0)
    eval_comment = ttk.Entry(eval_frame)
    eval_comment.grid(row=1, column=1)

    def submit_evaluation():
        sid = eval_id.get()
        evaluations[sid] = {"comment": eval_comment.get()}
        messagebox.showinfo("Success", "Evaluation submitted")

    ttk.Button(eval_frame, text="Submit Evaluation", command=submit_evaluation).grid(row=2, columnspan=2, pady=10)

    
    search_frame = ttk.LabelFrame(search_tab, text="Search & Status")
    search_frame.pack(fill="x", padx=20, pady=20)

    ttk.Label(search_frame, text="Student ID").grid(row=0, column=0)
    search_id = ttk.Entry(search_frame)
    search_id.grid(row=0, column=1)

    result_label = tk.Label(search_frame, text="", font=("Arial", 11), justify="left")
    result_label.grid(row=2, columnspan=2, pady=10)

    def search_student():
        sid = search_id.get()

        if sid in applications:
            data = applications[sid]

            report_status = "submitted" if sid in reports else "not submitted"
            eval_status = "submitted" if sid in evaluations else "not submitted"

            result_label.config(
                text=(
                    f"Student ID {sid} belongs to {data['name']}.\n"
                    f"Email: {data['email']}\n"
                    f"Application Status: {data['status']}\n"
                    f"Report: {report_status}\n"
                    f"Evaluation: {eval_status}"
                )
            )
        else:
            result_label.config(text="No student found with this ID.")

    ttk.Button(search_frame, text="Search", command=search_student).grid(row=1, columnspan=2, pady=5)

    root.mainloop()



show_login()