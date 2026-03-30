# CSC 312 / SEN 311 - Group E - Mid Semester Project
 
Flask User Authentication System
A simple, secure web application built with Flask and MySQL that allows users to sign up with hashed credentials. This project was developed as part of the SEN311 backend development assignment.

<br>

## Features
User Signup: Secure registration form with field validation.

Password Security: Implements werkzeug.security for password hashing (PBKDF2) before database storage.

Database Integration: Connects to a MySQL database using flask-mysqldb.

Bootstrap UI: Clean, responsive interface using Bootstrap 5.

<br>

## Tech Stack
Backend: Python / Flask

Database: MySQL (XAMPP / phpMyAdmin)

Frontend: HTML5, CSS3, Bootstrap 5

<br>

## Prerequisites
Before running this project, ensure you have the following installed:

- Python 3.x

- XAMPP (for Apache and MySQL)

- A virtual environment (.venv)

<br>

## Installation & Setup
### Database Setup

- Open XAMPP Control Panel

- Click Start for both Apache and MySQL

- Navigate to http://localhost/phpmyadmin.

- Create a new database named signup_database.

- Run the following SQL query in phpMyAdmin's SQL tab:

```sql
CREATE TABLE tbl_user (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);
```
<br>

### Application Setup

- Clone this repository or download the source code.

-  Activate your virtual environment:
    | Platform | Command |
    |----------|---------|
    | Windows | `.venv\Scripts\activate` |
    | Mac/Linux | `source venv/bin/activate` |

- Install required dependencies:

   **Using requirements.txt:**
   ```bash
   pip install -r requirements.txt
   ```

   **Manually:**
  ```bash
  pip install flask flask-mysqldb
  ```
  
<br>

### Running the App

- Open app.py and ensure the MySQL configuration matches your local settings (default XAMPP uses user root with an empty password).

- Start the server:

  ```bash
  python app.py
  ```

  Open your browser and visit: http://127.0.0.1:5000
  
<br>

## Project Structure
```
sen311/
├── app.py              # Main application logic & database config
├── templates/          # HTML files
│   ├── index.html      # Homepage
│   └── signup.html     # Registration form
└── README.md           # Documentation
```
