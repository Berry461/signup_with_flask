from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '' # Change this!
app.config['MYSQL_DB'] = 'sen311signup_database'

mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # 1. Capture form data
        username = request.form['username']
        password = request.form['password']
        
        # 2. Basic Validation
        if not username or not password:
            return "Please fill out all fields!"

        # 3. Hash the password for security
        hashed_pw = generate_password_hash(password)

        # 4. Save to Database
        cur = mysql.connection.cursor()
        try:
            cur.execute("INSERT INTO tbl_user(username, password_hash) VALUES (%s, %s)", (username, hashed_pw))
            mysql.connection.commit()
            cur.close()
            return "Signup Successful! <a href='/'>Go Home</a>"
        except Exception as e:
            # Check if the error code is for a duplicate entry
            if "1062" in str(e):
                return "Error: That username is already taken. Please try another one."
            return f"Database Error: {str(e)}"

    return render_template('signup.html')

if __name__ == '__main__':
    app.run(debug=True)