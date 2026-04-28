# Co-op Support Application (Python)
 
A desktop co-op management system built with Python and Tkinter. Supports three user roles — student, employer, and coordinator — each with a tailored dashboard and access controls.
 
## Features
 
### Authentication
- Role-based login system (Student, Employer, Coordinator)
- Credentials validated against predefined user accounts
### Student
- Submit co-op applications (name, student ID, email)
- Deadline enforcement — submissions blocked past the cutoff date
### Coordinator
- View and manage all submitted applications
- Accept or reject applications by student ID
- Submit and track progress reports
- Submit employer evaluations
- Search students by ID to view full status (application, report, evaluation)
- Dashboard with live stats — total applications, acceptance rate, report count
## Tech Stack
 
- **Language:** Python 3
- **GUI Framework:** Tkinter (ttk)
- **No external dependencies** — runs on standard Python
## How to Run
 
1. Make sure Python 3 is installed
2. Clone or download the repo
3. Run:
```bash
python Coop_Support_Application.py
```
 
### Default Login Credentials
 
| Role | Username | Password |
|---|---|---|
| Coordinator | `admin` | `123` |
| Student | `student` | `123` |
| Employer | `employer` | `123` |
 
## Requirements
 
- Python 3.8 or higher
- No additional packages required (Tkinter is included with Python)
