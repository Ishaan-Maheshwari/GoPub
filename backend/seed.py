from app import create_app, db
from app.models import Button, User, Medium, Course, Grade
import uuid

app = create_app()

with app.app_context():
    print("Seeding database...")
    
    # 1. Buttons
    buttons = [
        (1, "Phonetic"),
        (2, "Spelling"),
        (3, "Sentence"),
        (4, "Paragraph")
    ]
    
    for b_id, b_name in buttons:
        existing = Button.query.get(b_id)
        if not existing:
            btn = Button(id=b_id, name=b_name)
            db.session.add(btn)
            print(f"Added Button: {b_name}")
            
    # 2. Admin User
    admin_email = "admin@gopub.com"
    existing_admin = User.query.filter_by(email=admin_email).first()
    if not existing_admin:
        admin = User(
            id=str(uuid.uuid4()),
            name="Super Admin",
            email=admin_email,
            role="admin"
        )
        admin.set_password("admin123")
        db.session.add(admin)
        print(f"Added Admin User: {admin_email}")

    # 3. Sample Curriculum Data (Medium -> Course -> Grade)
    medium_name = "English"
    existing_medium = Medium.query.filter_by(name=medium_name).first()
    if not existing_medium:
        medium = Medium(name=medium_name, board="CBSE")
        db.session.add(medium)
        print(f"Added Medium: {medium_name}")
        
        course = Course(medium=medium, name="English")
        db.session.add(course)
        print(f"Added Course: English")
        
        for i in range(1, 4):
            grade = Grade(course=course, grade_label=f"Grade {i}")
            db.session.add(grade)
            print(f"Added Grade: Grade {i}")

    db.session.commit()
    print("Seeding complete.")
