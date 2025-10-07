from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
from extensions import db
from models import Child

app = Flask(__name__)
app.config.from_object('config')

db.init_app(app)

@app.route('/')
def dashboard():
    waitlist = Child.query.order_by(Child.created_at).all()
    return render_template('dashboard.html', waitlist=waitlist)

@app.route('/add', methods=['GET', 'POST'])
def add_child():
    if request.method == 'POST':
        name = request.form['name']
        parent_email = request.form['parent_email']
        age_group = request.form['age_group']
        desired_start = request.form['desired_start']
        new_child = Child(name=name, parent_email=parent_email,
                          age_group=age_group, desired_start=desired_start)
        db.session.add(new_child)
        db.session.commit()
        return redirect(url_for('dashboard'))
    return render_template('add_child.html')

@app.route('/confirm/<int:child_id>')
def confirm(child_id):
    child = Child.query.get(child_id)
    if child:
        child.status = 'Confirmed'
        db.session.commit()
    return render_template('confirm.html', child=child)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
