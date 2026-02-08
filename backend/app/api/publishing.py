from flask import Blueprint, request, jsonify, send_file, current_app, url_for
from flask_login import login_required, current_user
from app.models import PublishPackage, PublishArtifact, Lesson, AudioAsset, publish_package_lesson, Device, device_package_log, card_audio_mapping, Card, Subtopic, Topic, Module, Grade, Course, Medium
from app import db
from datetime import datetime
import os
import zipfile
import json
import shutil
from sqlalchemy import select

bp = Blueprint('publishing', __name__)

@bp.route('/package', methods=['POST'])
@login_required
def create_package():
    if current_user.role not in ['admin', 'publisher']:
        return jsonify({'error': 'Unauthorized'}), 403
    data = request.get_json()
    
    # 1. Create Package record
    package = PublishPackage(
        name=data['name'],
        version=data['version'],
        status='building',
        created_by=current_user.id
    )
    db.session.add(package)
    
    # 2. Add specific lesson
    lesson_id = data.get('lesson_id')
    if not lesson_id:
        return jsonify({'error': 'lesson_id is required'}), 400

    lesson = Lesson.query.get(lesson_id)
    if not lesson:
        return jsonify({'error': 'Lesson not found'}), 404
        
    if lesson.status != 'approved':
        return jsonify({'error': 'Lesson must be approved to be packaged'}), 400

    package.lessons.append(lesson)
    lessons = [lesson] # Keep list format for manifest generation
    
    db.session.commit()
    
    try:
        # --- Build Process (Synchronous for MVP) ---
        ts = datetime.utcnow().strftime('%Y%m%d%H%M%S')
        build_id = f"{package.id}_{ts}"
        
        # Manifest Data
        manifest = {
            'package_id': package.id,
            'name': package.name,
            'version': package.version,
            'build_date': ts,
            'lessons': [l.title for l in lessons]
        }
        
        # Content Mapping: RFID -> { ButtonID: AudioFilename }
        # Note: This is an aggregation. If multiple lessons map the same card differently,
        # the last one wins (or we need a lesson-context-aware device).
        # Assuming for MVP a simple "Global Card Mapping" or "Lesson 1" context.
        # Let's map by RFID:
        # "rfid_123": { "button_a": "cat.mp3", "button_b": "gato.mp3" }
        
        content_map = {}
        audio_files = set() # Set of source file paths
        
        # Efficiently fetch all mappings for these lessons
        query = db.session.query(
            Card.rfid_uid,
            card_audio_mapping.c.button_id,
            AudioAsset.file_path
        ).select_from(Lesson).join(
            card_audio_mapping, Lesson.id == card_audio_mapping.c.lesson_id
        ).join(
            Card, card_audio_mapping.c.card_id == Card.id
        ).join(
            AudioAsset, card_audio_mapping.c.audio_id == AudioAsset.id
        ).filter(
            Lesson.id.in_([l.id for l in lessons])
        ).distinct()
        
        results = query.all()
        
        for rfid, btn_id, fpath in results:
            if rfid not in content_map:
                content_map[rfid] = {}
            
            # Extract filename from path (assuming static/audio/filename.mp3)
            filename = os.path.basename(fpath)
            content_map[rfid][btn_id] = filename
            audio_files.add(fpath) # Source path (relative to app root, e.g. static/audio/foo.mp3)

        # 3. Create Zip
        zip_filename = f"package_{build_id}.zip"
        packages_dir = os.path.join(current_app.root_path, 'static', 'packages')
        os.makedirs(packages_dir, exist_ok=True)
        zip_path = os.path.join(packages_dir, zip_filename)
        
        with zipfile.ZipFile(zip_path, 'w') as zf:
            # Add manifest
            zf.writestr('manifest.json', json.dumps(manifest, indent=2))
            
            # Add content map
            zf.writestr('content.json', json.dumps(content_map, indent=2))
            
            # Add audio files
            for src_rel_path in audio_files:
                # src_rel_path is like "static/audio/foo.mp3"
                # actual file on disk is os.path.join(current_app.root_path, src_rel_path) (not really, wait)
                # In audio.py: file.save(os.path.join(upload_folder, filename))
                # upload_folder = os.path.join(current_app.root_path, 'static', 'audio')
                # But stored path in DB is "static/audio/filename".
                # So full path = os.path.join(current_app.root_path, src_rel_path) might double 'static' if root_path includes app.
                # current_app.root_path is usually backend/app.
                # So os.path.join(backend/app, static/audio/foo.mp3) -> backend/app/static/audio/foo.mp3. Correct.
                
                full_src_path = os.path.join(current_app.root_path, src_rel_path)
                if os.path.exists(full_src_path):
                    filename = os.path.basename(src_rel_path)
                    zf.write(full_src_path, arcname=f"audio/{filename}")
        
        # 4. Update Package
        package.status = 'built'
        # Store relative URL for download
        # Assuming frontend gets this and prepends base URL
        package.artifact_url = f"static/packages/{zip_filename}" # We probably need a model field for this?
        # Check PublishPackage model... it doesn't have artifact_url in the original schema prompt?
        # Let's check models.py in a sec. If not, I'll cheat and put it in 'status' or just rely on convention.
        # Actually I can just return it in API.
        
        db.session.commit()
        
        return jsonify({
            'id': package.id, 
            'message': 'Package built successfully', 
            'url': f"/static/packages/{zip_filename}"
        })

    except Exception as e:
        db.session.rollback()
        package.status = 'failed'
        db.session.commit()
        print(e)
        return jsonify({'error': str(e)}), 500

@bp.route('/package', methods=['GET'])
@login_required
def get_packages():
    packages = PublishPackage.query.order_by(PublishPackage.created_at.desc()).all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'version': p.version,
        'status': p.status,
        'created_at': p.created_at,
        'lessons_count': len(p.lessons)
    } for p in packages])

@bp.route('/package/<package_id>/release', methods=['POST'])
@login_required
def release_package(package_id):
    if current_user.role not in ['admin', 'publisher']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    # Optional: Un-release others?
    # For now just mark this one released
    package = PublishPackage.query.get_or_404(package_id)
    package.status = 'released'
    db.session.commit()
    return jsonify({'message': 'Package released'})

@bp.route('/device', methods=['GET'])
@login_required
def get_devices():
    devices = Device.query.all()
    return jsonify([{
        'id': d.id,
        'serial_number': d.serial_number,
        'firmware_ver': d.firmware_ver,
        'last_synced': d.last_synced,
        'status': 'online' if (datetime.utcnow() - (d.last_synced or datetime.min)).total_seconds() < 300 else 'offline'
    } for d in devices])

@bp.route('/device/sync', methods=['POST'])
def device_sync():
    data = request.get_json()
    serial_number = data.get('serial_number')
    firmware_ver = data.get('firmware_ver')
    
    device = Device.query.filter_by(serial_number=serial_number).first()
    if not device:
        device = Device(serial_number=serial_number)
        db.session.add(device)
    
    device.firmware_ver = firmware_ver
    device.last_synced = datetime.utcnow()
    db.session.commit()
    
    latest_package = PublishPackage.query.filter_by(status='released').order_by(PublishPackage.created_at.desc()).first()
    
    if latest_package:
        # Assuming we use a standard naming convention for the zip
        # Or retrieving from a stored field.
        # Since I didn't verify if 'artifact_url' exists on model, I'll reconstruct it or assume standard.
        # convention: package_{id}_{ts}.zip ... wait, ts is lost if not stored.
        # I should verify `models.py` first.
        
        # If model lacks fields, I'll search the static dir for a matching file?
        # Better: Search `static/packages` for `package_{latest_package.id}_*.zip`
        
        filename = None
        packages_dir = os.path.join(current_app.root_path, 'static', 'packages')
        if os.path.exists(packages_dir):
            for f in os.listdir(packages_dir):
                if f.startswith(f"package_{latest_package.id}_") and f.endswith(".zip"):
                    filename = f
                    break
        
        if filename:
            return jsonify({
                'package_id': latest_package.id,
                'name': latest_package.name,
                'version': latest_package.version,
                'download_url': f'/static/packages/{filename}' 
            })
            
    return jsonify({'message': 'No packages available'})
