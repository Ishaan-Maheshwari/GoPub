from app import db
from datetime import datetime
import uuid
from flask_login import UserMixin

def generate_uuid():
    return str(uuid.uuid4())

# Many-to-Many Association Tables
lesson_card = db.Table('lesson_card',
    db.Column('lesson_id', db.String(36), db.ForeignKey('lesson.id'), primary_key=True),
    db.Column('card_id', db.String(36), db.ForeignKey('card.id'), primary_key=True),
    db.Column('position_index', db.Integer)
)

card_audio_mapping = db.Table('card_audio_mapping',
    db.Column('lesson_id', db.String(36), db.ForeignKey('lesson.id'), primary_key=True),
    db.Column('card_id', db.String(36), db.ForeignKey('card.id'), primary_key=True),
    db.Column('button_id', db.Integer, db.ForeignKey('button.id'), primary_key=True),
    db.Column('audio_id', db.String(36), db.ForeignKey('audio_asset.id'))
)

publish_package_lesson = db.Table('publish_package_lesson',
    db.Column('package_id', db.String(36), db.ForeignKey('publish_package.id'), primary_key=True),
    db.Column('lesson_id', db.String(36), db.ForeignKey('lesson.id'), primary_key=True)
)

device_package_log = db.Table('device_package_log',
    db.Column('device_id', db.String(36), db.ForeignKey('device.id'), primary_key=True),
    db.Column('package_id', db.String(36), db.ForeignKey('publish_package.id'), primary_key=True),
    db.Column('synced_at', db.DateTime, default=datetime.utcnow)
)

class User(UserMixin, db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120), unique=True, index=True)
    role = db.Column(db.String(20)) # admin | creator | reviewer | operator
    password_hash = db.Column(db.String(128))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        from werkzeug.security import generate_password_hash
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password_hash, password)

class Medium(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    name = db.Column(db.String(50)) # English, Hindi
    board = db.Column(db.String(50)) # CBSE, ICSE, State
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    courses = db.relationship('Course', backref='medium', lazy='dynamic')

class Course(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    medium_id = db.Column(db.String(36), db.ForeignKey('medium.id'))
    name = db.Column(db.String(100)) # English, Maths, Science
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    grades = db.relationship('Grade', backref='course', lazy='dynamic')

class Grade(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    course_id = db.Column(db.String(36), db.ForeignKey('course.id'))
    grade_label = db.Column(db.String(20)) # KG, 1, 2, 3
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modules = db.relationship('Module', backref='grade', lazy='dynamic')

class Module(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    grade_id = db.Column(db.String(36), db.ForeignKey('grade.id'))
    title = db.Column(db.String(200))
    order_index = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    topics = db.relationship('Topic', backref='module', lazy='dynamic')

class Topic(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    module_id = db.Column(db.String(36), db.ForeignKey('module.id'))
    title = db.Column(db.String(200))
    order_index = db.Column(db.Integer)
    subtopics = db.relationship('Subtopic', backref='topic', lazy='dynamic')

class Subtopic(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    topic_id = db.Column(db.String(36), db.ForeignKey('topic.id'))
    title = db.Column(db.String(200))
    order_index = db.Column(db.Integer)
    lessons = db.relationship('Lesson', backref='subtopic', lazy='dynamic')

class Lesson(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    subtopic_id = db.Column(db.String(36), db.ForeignKey('subtopic.id'))
    title = db.Column(db.String(200))
    learning_objective = db.Column(db.Text)
    duration_minutes = db.Column(db.Integer)
    status = db.Column(db.String(20)) # draft | review | approved | published
    version = db.Column(db.String(20)) # 1.0.0
    created_by = db.Column(db.String(36), db.ForeignKey('user.id'))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    cards = db.relationship('Card', secondary=lesson_card, backref=db.backref('lessons', lazy='dynamic'))

class Card(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    rfid_uid = db.Column(db.String(50), unique=True)
    label = db.Column(db.String(50)) # A, B, 1, +
    card_type = db.Column(db.String(20)) # alphabet | number | symbol
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Button(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50)) # Phonetic, Spelling, Sentence, Paragraph

class AudioAsset(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    file_path = db.Column(db.Text)
    duration_ms = db.Column(db.Integer)
    language = db.Column(db.String(10)) # en, hi
    checksum = db.Column(db.String(64))
    uploaded_by = db.Column(db.String(36), db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class PublishPackage(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    name = db.Column(db.String(100))
    version = db.Column(db.String(20))
    status = db.Column(db.String(20)) # built | released | deprecated
    created_by = db.Column(db.String(36), db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    lessons = db.relationship('Lesson', secondary=publish_package_lesson, backref=db.backref('packages', lazy='dynamic'))

class PublishArtifact(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    package_id = db.Column(db.String(36), db.ForeignKey('publish_package.id'))
    path = db.Column(db.Text)
    checksum = db.Column(db.String(64))
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)

class Device(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    serial_number = db.Column(db.String(100))
    firmware_ver = db.Column(db.String(50))
    last_synced = db.Column(db.DateTime)
    
    packages_synced = db.relationship('PublishPackage', secondary=device_package_log, backref=db.backref('devices', lazy='dynamic'))
