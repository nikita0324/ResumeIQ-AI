from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
import PyPDF2

from analyzer import (
    extract_skills,
    calculate_ats_score,
    get_resume_suggestions
)

app = Flask(__name__)

app.secret_key = "resume_secret"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db = SQLAlchemy(app)


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100))

    password = db.Column(db.String(100))

@app.route('/register', methods=['GET', 'POST'])

def register():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']

        user = User(username=username, password=password)

        db.session.add(user)

        db.session.commit()

        return redirect('/login')

    return render_template(
        'register.html',
        theme=session.get('theme', 'dark')
    )


@app.route('/login', methods=['GET', 'POST'])

def login():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']

        user = User.query.filter_by(
            username=username,
            password=password
        ).first()

        if user:

            session['user'] = username

            return redirect('/')

    return render_template(
        'login.html',
        theme=session.get('theme', 'dark')
    )



@app.route('/', methods=['GET', 'POST'])

def home():

    if 'user' not in session:

        return redirect('/login')

    skills = []

    ats_score = 0

    suggestions = []

    if request.method == 'POST':

        pdf = request.files['resume']

        text = ""

        reader = PyPDF2.PdfReader(pdf)

        for page in reader.pages:

            text += page.extract_text()

        skills = extract_skills(text)

        ats_score = calculate_ats_score(skills)

        suggestions = get_resume_suggestions(ats_score)

    return render_template(
        'index.html',
        skills=skills,
        ats_score=ats_score,
        suggestions=suggestions,
        theme=session.get('theme', 'dark')
    )

@app.route('/profile')

def profile():

    return render_template(
        'profile.html',
        theme=session.get('theme', 'dark')
    )




@app.route('/set_theme/<theme>')

def set_theme(theme):

    session['theme'] = theme

    return redirect(request.referrer)


@app.route('/logout')

def logout():

    session.pop('user', None)

    return redirect('/login')

if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    app.run(debug=True)