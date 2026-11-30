from datetime import datetime
from flask import Flask, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy

# Initialize the Flask app and configure the SQLite database
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model representing a single study session entry
class StudyLog(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  subject = db.Column(db.String(100), nullable=False)
  duration = db.Column(db.Float, nullable=False)  # Duration in hours
  date = db.Column(db.String(20), nullable=False)

# Create the database tables if they don't exist yet
with app.app_context():
  db.create_all()

# Home route: fetches all study logs and calculates total hours studied
@app.route('/')
def index():
  logs = StudyLog.query.all()
  total_hours = sum(log.duration for log in logs)
  return render_template('index.html', logs=logs, total_hours=round(total_hours, 2))

# Add route: validates form input and saves a new study log to the database
@app.route('/add', methods=['POST'])
def add_log():
  subject = request.form.get('subject', '').strip()
  raw_duration = request.form.get('duration', '').strip()
  date = request.form.get('date') or datetime.now().strftime('%Y-%m-%d')

  if not subject or not raw_duration:
    return redirect(url_for('index'))

  try:
    duration = float(raw_duration)
    if duration <= 0:
      return redirect(url_for('index'))
  except ValueError:
    return redirect(url_for('index'))

  new_log = StudyLog(subject=subject, duration=duration, date=date)
  db.session.add(new_log)
  db.session.commit()
  return redirect(url_for('index'))

# Delete route: removes a specific study log by its ID
@app.route('/delete/<int:id>', methods=['POST'])
def delete_log(id):
  log = StudyLog.query.get_or_404(id)
  db.session.delete(log)
  db.session.commit()
  return redirect(url_for('index'))

# Edit route: displays the edit form (GET) and saves updated log details (POST)
@app.route('/edit/<int:log_id>', methods=['GET', 'POST'])
def edit_log(log_id):
  log = StudyLog.query.get_or_404(log_id)

  if request.method == 'POST':
    log.subject = request.form['subject']
    log.duration = float(request.form['duration'])
    log.date = request.form.get('date') or log.date
    db.session.commit()
    return redirect(url_for('index'))

  return render_template('edit.html', log=log)

# Run the Flask development server
if __name__ == '__main__':
  app.run(debug=True)
