from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///appointments.db'
db = SQLAlchemy(app)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    time = db.Column(db.String(10), nullable=False)
    reason = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Home page
@app.route('/')
def home():
    return render_template('home.html')

# Booking form
@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        date = request.form['date']
        time = request.form['time']
        reason = request.form['reason']

        appointment = Appointment(name=name, email=email, date=date, time=time, reason=reason)
        db.session.add(appointment)
        db.session.commit()

        return redirect('/appointments')
    return render_template('book.html')

# Admin: view all appointments
@app.route('/appointments')
def appointments():
    all_appointments = Appointment.query.order_by(Appointment.created_at.desc()).all()
    return render_template('appointments.html', appointments=all_appointments)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
