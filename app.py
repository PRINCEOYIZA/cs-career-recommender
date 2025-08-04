import os
from flask import Flask, render_template, request
from flask_mysqldb import MySQL
from model import predict_career

# Flask app setup
env = os.environ
app = Flask(__name__)

# MySQL configuration via environment variables
def getenv(key, default=""):
    return env.get(key, default)

app.config['MYSQL_HOST'] = getenv('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = getenv('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = getenv('MYSQL_PASSWORD', '')
app.config['MYSQL_DB'] = getenv('MYSQL_DB', 'cs_career_recommender')

mysql = MySQL(app)

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Collect form data
    name = request.form['name']
    gpa = float(request.form['gpa'])
    preferred_area = request.form['preferred_area']
    programming_skill = int(request.form['programming_skill'])
    communication_skill = int(request.form['communication_skill'])
    problem_solving = int(request.form['problem_solving'])
    interest_software = int(request.form['interest_software'])
    interest_data = int(request.form['interest_data'])
    interest_networking = int(request.form['interest_networking'])

    # Save student profile
    cur = mysql.connection.cursor()
    cur.execute(
        """
        INSERT INTO students (
            name, gpa, preferred_area, programming_skill, communication_skill,
            problem_solving, interest_software, interest_data, interest_networking
        ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (name, gpa, preferred_area, programming_skill, communication_skill,
         problem_solving, interest_software, interest_data, interest_networking)
    )
    mysql.connection.commit()

    # Get the new student_id
    cur.execute("SELECT LAST_INSERT_ID()")
    student_id = cur.fetchone()[0]

    # Prepare features for prediction
    area_map = {'ai': 0, 'web': 1, 'networking': 2, 'mobile': 3, 'database': 4, 'general': 5}
    area_code = area_map[preferred_area]
    features = [
        gpa, area_code, programming_skill, communication_skill,
        problem_solving, interest_software, interest_data, interest_networking
    ]

    # Predict career
    career = predict_career(features)

    # Save recommendation
    cur.execute(
        "INSERT INTO recommendations (student_id, recommended_career) VALUES (%s, %s)",
        (student_id, career)
    )
    mysql.connection.commit()
    cur.close()

    # Generate reasons
    reasons = []
    if programming_skill >= 4:
        reasons.append("Strong programming skills")
    if gpa >= 3.5:
        reasons.append("High GPA indicating academic excellence")
    if interest_data >= 4 and career in ["AI Engineer", "Data Analyst"]:
        reasons.append("High interest in data and AI technologies")
    if interest_software >= 4 and career in ["Web Developer", "Mobile App Developer", "Software Developer"]:
        reasons.append("Strong interest in software development")
    if interest_networking >= 4 and career == "Network Administrator":
        reasons.append("Strong interest in networking and security")
    if communication_skill >= 4:
        reasons.append("Good communication skills for team collaboration")

    return render_template('result.html', career=career, reasons=reasons)
