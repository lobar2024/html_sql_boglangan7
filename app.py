employee_task = db.Table('employee_task',
    db.Column('employee_id', db.Integer, db.ForeignKey('employees.id')),
    db.Column('task_id', db.Integer, db.ForeignKey('tasks.id'))
)


class Employees(db.Model):
    __tablename__ = 'employees'
    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(50))

    tasks = db.relationship('Tasks', secondary=employee_task, backref='employees')
