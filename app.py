from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from scraper import fetch_case_data

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///court_cases.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class CourtCase(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    case_type = db.Column(db.String(20))
    case_number = db.Column(db.String(20))
    case_year = db.Column(db.String(10))
    petitioner = db.Column(db.String(100))
    respondent = db.Column(db.String(100))
    status = db.Column(db.String(100))
    hearing_date = db.Column(db.String(50))
    pdf_link = db.Column(db.String(200))

# Create DB if it doesn’t exist
with app.app_context():
    db.create_all()

# Home page (form input)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        case_type = request.form['case_type']
        case_number = request.form['case_number']
        case_year = request.form['case_year']

        data = fetch_case_data(case_type, case_number, case_year)

        # Save to database
        new_case = CourtCase(
            case_type=case_type,
            case_number=case_number,
            case_year=case_year,
            petitioner=data["petitioner"],
            respondent=data["respondent"],
            status=data["status"],
            hearing_date=data["hearing_date"],
            pdf_link=data["pdf_link"]
        )
        db.session.add(new_case)
        db.session.commit()

        return render_template('result.html', data=data)

    return render_template('index.html')

# View saved cases
@app.route('/cases')
def show_cases():
    all_cases = CourtCase.query.all()
    return render_template('cases.html', cases=all_cases)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
