from flask_wtf import FlaskForm
from wtforms.fields import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length

class loginForm(FlaskForm):
    username = StringField("username", validators=([
                DataRequired(),
                Length(min = 5, max = 8)
    ]))

    password  = PasswordField("password", validators=([
                DataRequired(),
                Length(min = 8)
    ]))
    
    remember = BooleanField("Remeber me")
    submit = SubmitField("login")