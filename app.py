from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired, ValidationError
from flask_bootstrap import Bootstrap

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secretkey'
Bootstrap(app)

def validate_end_date(form, field):
    if form.start_date.data and field.data and field.data < form.start_date.data:
        raise ValidationError("End date cannot be before start date.")

class MyForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    department = StringField("Department", validators=[DataRequired()])
    reason = TextAreaField("Reason", validators=[DataRequired()])
    start_date = DateField("Start Date", validators=[DataRequired()])
    end_date = DateField("End Date", validators=[DataRequired(), validate_end_date])
    submit = SubmitField("Submit")

@app.route("/", methods=["GET", "POST"])
def index():
    form = MyForm()
    if form.validate_on_submit():
        days = (form.end_date.data - form.start_date.data).days
        flash(f"Leave applied for {days} days.", "success")
        return redirect(url_for('index'))
    return render_template("form.html", form=form, title="Leave Application Form")

if __name__ == "__main__":
    app.run(debug=False)
