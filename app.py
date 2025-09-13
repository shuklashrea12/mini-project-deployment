from flask import Flask, render_template, request
import mysql.connector
from mysql.connector import Error

db_config = {
    'host': 'localhost',
    'database': 'project',
    'user': 'root',
    'password': 'India@12345'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

app = Flask(__name__)

@app.route('/')
def sign_up():
    return render_template('index.html')

@app.route('/signup', methods=['POST'])
def signup():
    name = request.form['name']
    password = request.form['password']

    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO student (name, password) VALUES (%s, %s)", (name, password))
            connection.commit()
            return render_template('homepage.html')
        except Error as e:
            return f"Error: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."


@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/employeedetails')
def employeedetails():
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM employee")  
            employee= cursor.fetchall()
            return render_template('employeedetails.html', employee=employee)
        except Error as e:
            return f"Error: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."

@app.route('/employee')
def employee():
    return render_template('employee.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
