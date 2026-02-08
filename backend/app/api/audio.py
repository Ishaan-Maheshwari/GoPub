from flask import Blueprint, request, jsonify, send_from_directory, current_app
from flask_login import login_required, current_user
from app.models import AudioAsset, Card, Button, card_audio_mapping
from app import db
from sqlalchemy import text
import os
import hashlib
from datetime import datetime

bp = Blueprint('audio', __name__)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'mp3', 'wav', 'ogg'}

@bp.route('/audio/upload', methods=['POST'])
@login_required
def upload_audio():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        # Calculate checksum to avoid duplicates? Or just use filename?
        # Filename might collide. Use UUID or timestamp.
        ext = file.filename.rsplit('.', 1)[1].lower()
        filename = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{file.filename}"
        
        upload_folder = os.path.join(current_app.root_path, 'static', 'audio')
        os.makedirs(upload_folder, exist_ok=True)
        
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        
        # Create AudioAsset record
        audio = AudioAsset(
            file_path=f"static/audio/{filename}",
            duration_ms=0, # Need to extract duration later or from frontend
            language=request.form.get('language', 'en'),
            uploaded_by=current_user.id
        )
        db.session.add(audio)
        db.session.commit()
        
        return jsonify({'id': audio.id, 'file_path': audio.file_path, 'message': 'Audio uploaded'})
    
    return jsonify({'error': 'Invalid file type'}), 400

@bp.route('/audio', methods=['GET'])
@login_required
def get_audio_assets():
    assets = AudioAsset.query.all()
    return jsonify([{
        'id': a.id,
        'file_path': a.file_path,
        'language': a.language,
        'created_at': a.created_at
    } for a in assets])

@bp.route('/card/<card_id>/button/<button_id>/audio', methods=['POST'])
@login_required
def map_audio_to_button(card_id, button_id):
    data = request.get_json()
    lesson_id = data['lesson_id']
    audio_id = data['audio_id']
    
    # Check if mapping exists
    # If using SQLAlchemy core table, use delete + insert or update
    # card_audio_mapping is a Table object
    
    stmt_del = card_audio_mapping.delete().where(
        (card_audio_mapping.c.lesson_id == lesson_id) &
        (card_audio_mapping.c.card_id == card_id) &
        (card_audio_mapping.c.button_id == button_id)
    )
    db.session.execute(stmt_del)
    
    stmt_ins = card_audio_mapping.insert().values(
        lesson_id=lesson_id,
        card_id=card_id,
        button_id=button_id,
        audio_id=audio_id
    )
    db.session.execute(stmt_ins)
    db.session.commit()
    
    return jsonify({'message': 'Audio mapped to button'})

@bp.route('/lesson/<lesson_id>/card/<card_id>/audio', methods=['GET'])
@login_required
def get_card_audio(lesson_id, card_id):
    # Get all audio for this card in this lesson
    results = db.session.query(card_audio_mapping, AudioAsset).join(
        AudioAsset, card_audio_mapping.c.audio_id == AudioAsset.id
    ).filter(
        card_audio_mapping.c.lesson_id == lesson_id,
        card_audio_mapping.c.card_id == card_id
    ).all()
    
    mappings = []
    for mapping, audio in results:
        mappings.append({
            'button_id': mapping.button_id,
            'audio_id': audio.id,
            'file_path': audio.file_path,
            'language': audio.language
        })
        
    return jsonify(mappings)

@bp.route('/button', methods=['GET'])
@login_required
def get_buttons():
    buttons = Button.query.all()
    return jsonify([{
        'id': b.id,
        'name': b.name,
        'icon': b.icon,
        'description': b.description
    } for b in buttons])
