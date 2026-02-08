from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.models import Lesson, Card, Button, lesson_card, card_audio_mapping
from app import db
from sqlalchemy import text

bp = Blueprint('lesson_card', __name__)

# --- Lesson ---
@bp.route('/lesson', methods=['POST'])
@login_required
def create_lesson():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    lesson = Lesson(
        subtopic_id=data['subtopic_id'],
        title=data['title'],
        learning_objective=data.get('learning_objective'),
        duration_minutes=data.get('duration_minutes', 0),
        status='draft',
        version='0.0.1',
        created_by=current_user.id
    )
    db.session.add(lesson)
    db.session.commit()
    return jsonify({'id': lesson.id, 'message': 'Lesson created'})

@bp.route('/lesson', methods=['GET'])
@login_required
def get_lessons():
    subtopic_id = request.args.get('subtopic_id')
    query = Lesson.query
    if subtopic_id:
        query = query.filter_by(subtopic_id=subtopic_id)
    
    lessons = query.all()
    return jsonify([{
        'id': l.id,
        'title': l.title,
        'subtopic_id': l.subtopic_id,
        'status': l.status
    } for l in lessons])

@bp.route('/lesson/<lesson_id>', methods=['GET'])
@login_required
def get_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    cards = []
    # Join lesson_card table to get position
    results = db.session.query(Card, lesson_card.c.position_index).join(
        lesson_card, (lesson_card.c.card_id == Card.id)
    ).filter(lesson_card.c.lesson_id == lesson.id).order_by(lesson_card.c.position_index).all()

    for card, pos in results:
        cards.append({
            'id': card.id,
            'rfid_uid': card.rfid_uid,
            'label': card.label,
            'card_type': card.card_type,
            'position_index': pos
        })

    return jsonify({
        'id': lesson.id,
        'title': lesson.title,
        'subtopic_id': lesson.subtopic_id,
        'learning_objective': lesson.learning_objective,
        'duration_minutes': lesson.duration_minutes,
        'status': lesson.status,
        'version': lesson.version,
        'cards': cards
    })

@bp.route('/lesson/<lesson_id>', methods=['PUT'])
@login_required
def update_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    if current_user.role not in ['admin', 'creator']: # Add check if user is owner if needed
        return jsonify({'error': 'Unauthorized'}), 403
    
    if lesson.status != 'draft':
        return jsonify({'error': 'Cannot edit non-draft lesson'}), 400

    data = request.get_json()
    if 'title' in data: lesson.title = data['title']
    if 'learning_objective' in data: lesson.learning_objective = data['learning_objective']
    if 'duration_minutes' in data: lesson.duration_minutes = data['duration_minutes']
    
    db.session.commit()
    return jsonify({'message': 'Lesson updated'})

@bp.route('/lesson/<lesson_id>/status', methods=['PUT'])
@login_required
def update_lesson_status(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    data = request.get_json()
    new_status = data.get('status')
    
    if not new_status:
        return jsonify({'error': 'Status is required'}), 400
        
    # State Machine / Permissions
    # draft -> review (Owner/Admin)
    # review -> approved (Admin/Reviewer)
    # review -> draft (Admin/Reviewer - "Request Changes")
    # approved -> draft (Admin/Reviewer - "Unpublish")
    
    if new_status == 'review':
        if lesson.status != 'draft':
            return jsonify({'error': 'Can only submit drafts for review'}), 400
        # Owner check (or admin)
        if current_user.role not in ['admin', 'creator'] and current_user.id != lesson.created_by:
             return jsonify({'error': 'Unauthorized'}), 403
             
    elif new_status == 'approved':
        if lesson.status != 'review':
             return jsonify({'error': 'Can only approve lessons in review'}), 400
        if current_user.role not in ['admin', 'reviewer']:
             return jsonify({'error': 'Only admins or reviewers can approve'}), 403

    elif new_status == 'draft':
        # Rejecting or Unpublishing
        if current_user.role not in ['admin', 'reviewer'] and current_user.id != lesson.created_by: # Owner can pull back? maybe.
             return jsonify({'error': 'Unauthorized'}), 403
             
    else:
        return jsonify({'error': 'Invalid status'}), 400

    lesson.status = new_status
    db.session.commit()
    return jsonify({'message': f'Lesson status updated to {new_status}'})

@bp.route('/lesson/<lesson_id>', methods=['DELETE'])
@login_required
def delete_lesson(lesson_id):
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
        
    lesson = Lesson.query.get_or_404(lesson_id)
    
    # 1. Delete lesson_card associations
    stmt = lesson_card.delete().where(lesson_card.c.lesson_id == lesson_id)
    db.session.execute(stmt)

    # 2. Delete card_audio_mappings
    stmt2 = card_audio_mapping.delete().where(card_audio_mapping.c.lesson_id == lesson_id)
    db.session.execute(stmt2)
    
    # 3. Delete lesson (PublishPackage associations might need handling if we want to cascade, 
    # but normally we shouldn't delete a lesson that is part of a package? 
    # For now, let's assume we can, or DB constraints will fail.)
    
    db.session.delete(lesson)
    db.session.commit()
    return jsonify({'message': 'Lesson deleted'})

# --- Card ---
@bp.route('/card', methods=['POST'])
@login_required
def create_card():
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    # Check if RFID exists
    if Card.query.filter_by(rfid_uid=data['rfid_uid']).first():
         return jsonify({'error': 'Card with this RFID already exists'}), 400

    card = Card(
        rfid_uid=data['rfid_uid'],
        label=data.get('label'),
        card_type=data.get('card_type')
    )
    db.session.add(card)
    db.session.commit()
    return jsonify({'id': card.id, 'message': 'Card created'})

@bp.route('/card', methods=['GET'])
@login_required
def get_cards():
    cards = Card.query.all()
    return jsonify([{
        'id': c.id,
        'rfid_uid': c.rfid_uid,
        'label': c.label,
        'card_type': c.card_type
    } for c in cards])

# --- Lesson Card Mapping ---
@bp.route('/lesson/<lesson_id>/assign_card', methods=['POST'])
@login_required
def assign_card(lesson_id):
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    lesson = Lesson.query.get_or_404(lesson_id)
    if lesson.status != 'draft':
        return jsonify({'error': 'Cannot edit non-draft lesson'}), 400

    data = request.get_json()
    card_id = data['card_id']
    position_index = data.get('position_index', 0)

    # Check if card exists
    card = Card.query.get_or_404(card_id)

    # Insert into lesson_card
    stmt = lesson_card.insert().values(
        lesson_id=lesson_id, 
        card_id=card_id, 
        position_index=position_index
    )
    try:
        db.session.execute(stmt)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to assign card (maybe already assigned?)'}), 400

    return jsonify({'message': 'Card assigned to lesson'})

@bp.route('/lesson/<lesson_id>/card/<card_id>', methods=['DELETE'])
@login_required
def remove_card_from_lesson(lesson_id, card_id):
    if current_user.role not in ['admin', 'creator']:
        return jsonify({'error': 'Unauthorized'}), 403
        
    stmt = lesson_card.delete().where(
        (lesson_card.c.lesson_id == lesson_id) & 
        (lesson_card.c.card_id == card_id)
    )
    db.session.execute(stmt)
    db.session.commit()
    return jsonify({'message': 'Card removed from lesson'})
