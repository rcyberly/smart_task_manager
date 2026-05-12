from flask import Blueprint, request, jsonify
from flask_login import current_user, login_required
from database.models import db, Task
from services.analytics import get_task_analytics

task_bp = Blueprint('task', __name__)

@task_bp.route('/api/tasks', methods=['GET'])
@login_required
def get_tasks():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    stats = get_task_analytics(tasks)
    
    task_list = [{
        'id': t.id,
        'title': t.title,
        'status': t.status,
        'priority': t.priority
    } for t in tasks]
    
    return jsonify({'tasks': task_list, 'stats': stats})

@task_bp.route('/api/tasks', methods=['POST'])
@login_required
def add_task():
    data = request.json
    new_task = Task(
        title=data['title'],
        description=data.get('description', ''),
        priority=data.get('priority', 'Medium'),
        user_id=current_user.id
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify({'message': 'Task added successfully!'}), 201

@task_bp.route('/api/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(task)
    db.session.commit()
    return jsonify({'message': 'Task deleted'})

@task_bp.route('/api/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.json
    
    task.status = data.get('status', task.status)
    db.session.commit()
    return jsonify({'message': 'Task updated'})