from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_user, logout_user, login_required
from werkzeug.security import check_password_hash, generate_password_hash

from app.forms.loginForm import loginForm
from app.models.users import User
from app.forms.resetUserForm import ResetUserForm
from app.extensions import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))

@auth_bp.route("/reset", methods=["GET", "POST"])
def reset():
    form = ResetUserForm()
    if form.validate_on_submit():
        msg=""
        user = User.query.filter_by(username=form.username.data).first()
        if user:
            user.password = generate_password_hash(form.new_password.data)
            db.session.commit()
            msg="Succsess reset password"
    return render_template("reset.html", form=form)

@auth_bp.route("/login", methods = ["GET", "POST"])
def login():
    form = loginForm()
    erros = []

    if form.validate_on_submit():
        user  = User.query.filter_by(username = form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            next = request.args.get("next")

            return redirect(next or url_for("main.profile"))
        else:
            erros.append("Something went wrong")
    else:
        print(form.errors)

    return render_template("auth/login.html", form=form, erros=erros)