from flask import Flask, render_template, request, redirect, flash, url_for
from flask_sqlalchemy import SQLAlchemy
from config import Config
from models import db, Patient

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Создаем таблицы при запуске приложения
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    patients = Patient.query.all()
    return render_template('index.html', patients=patients)

@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        try:
            name = request.form['name']
            details = request.form['details']
            weight = float(request.form['weight'])
            age = float(request.form['age'])
            owner_name = request.form['owner_name']

            if weight < 0 or age < 0:
                raise ValueError("Вес и возраст не могут быть отрицательными")

            patient = Patient(
                name=name,
                details=details,
                weight=weight,
                age=age,
                owner_name=owner_name
            )

            db.session.add(patient)
            db.session.commit()
            flash('Пациент успешно добавлен', 'success')
            return redirect(url_for('index'))

        except (ValueError, KeyError) as e:
            flash(f'Ошибка при добавлении пациента: {str(e)}', 'danger')
            return render_template('add.html')

    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):
    patient = Patient.query.get_or_404(id)

    if request.method == 'POST':
        try:
            patient.name = request.form['name']
            patient.details = request.form['details']
            patient.weight = float(request.form['weight'])
            patient.age = float(request.form['age'])
            patient.owner_name = request.form['owner_name']

            if patient.weight < 0 or patient.age < 0:
                raise ValueError("Вес и возраст не могут быть отрицательными")

            db.session.commit()
            flash('Пациент успешно обновлен', 'success')
            return redirect(url_for('index'))

        except (ValueError, KeyError) as e:
            flash(f'Ошибка при обновлении пациента: {str(e)}', 'danger')

    return render_template('edit.html', patient=patient)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_patient(id):
    try:
        patient = Patient.query.get_or_404(id)
        db.session.delete(patient)
        db.session.commit()
        flash('Пациент успешно удален', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Ошибка при удалении пациента: {str(e)}', 'danger')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
