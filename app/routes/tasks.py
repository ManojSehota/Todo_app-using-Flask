from flask import Blueprint,redirect,render_template,request,url_for,session,flash
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/')
def view_tasks():
  if 'user' not in session:
    return redirect(url_for('auth.login'))
  
  tasks = Task.query.all()
  return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add', methods=['POST'])
def add_task():
  if 'user' not in session:
    return redirect(url_for('auth.login'))
  
  title = request.form.get('title')
  if title:
    new_task = Task(title=title, status='Pending')
    db.session.add(new_task)
    db.session.commit()
    flash('Task added successfully', 'success')
  return redirect(url_for('tasks.view_tasks'))  

@tasks_bp.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_status(task_id):
  task = Task.query.get(task_id)

  if task:
    if task.status.lower() == 'pending':
      task.status = 'Working'
    elif task.status.lower() == 'working':
      task.status = 'Done'
    else:
      task.status = 'Pending'

    db.session.commit()
  return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/delete/<int:task_id>')
def delete(task_id):
  task = Task.query.get(task_id)
  if task:
        db.session.delete(task)
        db.session.commit()
        flash('Task deleted successfully', 'info')

  return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/update/<int:task_id>', methods=['POST', 'GET'])
def update(task_id):
  if request.method=='POST':
    title = request.form.get('title')
    task = Task.query.filter_by(id=task_id).first()
    task.title=title
    db.session.add(task)
    db.session.commit()
    return redirect(url_for('tasks.view_tasks'))
  task = Task.query.filter_by(id=task_id).first()  
  return render_template('update.html', task=task)

@tasks_bp.route('/clear', methods=['POST'])
def clear_tasks():
  Task.query.delete()
  db.session.commit()
  flash('All Tasks Cleared','info')
  return redirect(url_for('tasks.view_tasks'))
