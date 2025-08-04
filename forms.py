from flask_wtf import FlaskForm
from wtforms import StringField, FloatField
from wtforms.validators import DataRequired, NumberRange

class PatientForm(FlaskForm):
    name = StringField('Имя', validators=[DataRequired()])
    details = StringField('Детали', validators=[DataRequired()])
    weight = FloatField('Вес', validators=[DataRequired(), NumberRange(min=0)])
    age = FloatField('Возраст', validators=[DataRequired(), NumberRange(min=0)])
    owner_name = StringField('Владелец', validators=[DataRequired()])
