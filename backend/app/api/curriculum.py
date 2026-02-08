from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.models import Medium, Course, Grade, Module, Topic, Subtopic
from app import db

bp = Blueprint('curriculum', __name__)

# --- Medium ---
@bp.route('/medium', methods=['GET'])
@login_required
def get_mediums():
    mediums = Medium.query.all()
    return jsonify([{
        'id': m.id,
        'name': m.name,
        'board': m.board,
        'courses_count': m.courses.count()
    } for m in mediums])

@bp.route('/medium', methods=['POST'])
@login_required
def create_medium():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    medium = Medium(name=data['name'], board=data.get('board'))
    db.session.add(medium)
    db.session.commit()
    return jsonify({'id': medium.id, 'message': 'Medium created'})

# --- Course ---
@bp.route('/medium/<medium_id>/courses', methods=['GET'])
@login_required
def get_courses(medium_id):
    courses = Course.query.filter_by(medium_id=medium_id).all()
    return jsonify([{
        'id': c.id,
        'name': c.name,
        'grades_count': c.grades.count()
    } for c in courses])

@bp.route('/course', methods=['POST'])
@login_required
def create_course():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    course = Course(medium_id=data['medium_id'], name=data['name'])
    db.session.add(course)
    db.session.commit()
    return jsonify({'id': course.id, 'message': 'Course created'})

# --- Grade ---
@bp.route('/course/<course_id>/grades', methods=['GET'])
@login_required
def get_grades(course_id):
    grades = Grade.query.filter_by(course_id=course_id).all()
    return jsonify([{
        'id': g.id,
        'grade_label': g.grade_label,
        'modules_count': g.modules.count()
    } for g in grades])

@bp.route('/grade', methods=['POST'])
@login_required
def create_grade():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    grade = Grade(course_id=data['course_id'], grade_label=data['grade_label'])
    db.session.add(grade)
    db.session.commit()
    return jsonify({'id': grade.id, 'message': 'Grade created'})

# --- Module ---
@bp.route('/grade/<grade_id>/modules', methods=['GET'])
@login_required
def get_modules(grade_id):
    modules = Module.query.filter_by(grade_id=grade_id).order_by(Module.order_index).all()
    return jsonify([{
        'id': m.id,
        'title': m.title,
        'order_index': m.order_index,
        'topics_count': m.topics.count()
    } for m in modules])

@bp.route('/module', methods=['POST'])
@login_required
def create_module():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    module = Module(grade_id=data['grade_id'], title=data['title'], order_index=data.get('order_index', 0))
    db.session.add(module)
    db.session.commit()
    return jsonify({'id': module.id, 'message': 'Module created'})

# --- Topic ---
@bp.route('/module/<module_id>/topics', methods=['GET'])
@login_required
def get_topics(module_id):
    topics = Topic.query.filter_by(module_id=module_id).order_by(Topic.order_index).all()
    return jsonify([{
        'id': t.id,
        'title': t.title,
        'order_index': t.order_index,
        'subtopics_count': t.subtopics.count()
    } for t in topics])

@bp.route('/topic', methods=['POST'])
@login_required
def create_topic():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    topic = Topic(module_id=data['module_id'], title=data['title'], order_index=data.get('order_index', 0))
    db.session.add(topic)
    db.session.commit()
    return jsonify({'id': topic.id, 'message': 'Topic created'})

# --- Subtopic ---
@bp.route('/topic/<topic_id>/subtopics', methods=['GET'])
@login_required
def get_subtopics(topic_id):
    subtopics = Subtopic.query.filter_by(topic_id=topic_id).order_by(Subtopic.order_index).all()
    return jsonify([{
        'id': s.id,
        'title': s.title,
        'order_index': s.order_index,
        'lessons_count': s.lessons.count()
    } for s in subtopics])

@bp.route('/subtopic', methods=['POST'])
@login_required
def create_subtopic():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    subtopic = Subtopic(topic_id=data['topic_id'], title=data['title'], order_index=data.get('order_index', 0))
    db.session.add(subtopic)
    db.session.commit()
    return jsonify({'id': subtopic.id, 'message': 'Subtopic created'})
