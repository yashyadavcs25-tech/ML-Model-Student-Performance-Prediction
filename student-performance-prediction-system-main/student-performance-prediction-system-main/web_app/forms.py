"""
Web Forms
"""

from flask_wtf import FlaskForm
from wtforms import StringField, FloatField
from wtforms.validators import DataRequired


class PredictionForm(FlaskForm):
    """Form for student prediction"""
    student_id = StringField('Student ID', validators=[DataRequired()])
    age = FloatField('Age', validators=[DataRequired()])
    attendance_rate = FloatField('Attendance Rate', validators=[DataRequired()])
