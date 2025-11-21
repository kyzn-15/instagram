from flask_wtf import FlaskForm
from wtforms.fields import StringField, PasswordField, SubmitField
from wtforms.validators import Length, EqualTo, DataRequired

class ResetUserForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    new_password = StringField("New Password", validators=[Length(min=8)])
    confirm_password = PasswordField("Confirm Password", validators=[Length(min=8), EqualTo("new_password")])
    submit = SubmitField("Submit")
    
