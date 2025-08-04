from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Patient(db.Model):
    __tablename__ = 'patient'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    details = db.Column(db.String(100), nullable=False)
    weight = db.Column(db.Float, nullable=False)
    age = db.Column(db.Float, nullable=False)
    owner_name = db.Column(db.String(250), nullable=False)

    def __init__(self, name, details, weight, age, owner_name):
        if weight < 0 or age < 0:
            raise ValueError("Вес и возраст не могут быть отрицательными")
        self.name = name
        self.details = details
        self.weight = weight
        self.age = age
        self.owner_name = owner_name

    def __repr__(self):
        return (f"Patient(name='{self.name}', details='{self.details}', "
                f"weight='{self.weight}', age='{self.age}', owner_name='{self.owner_name}')")
