from faker import Faker
from config import app, db
from models import User, Note

fake = Faker()

with app.app_context():
    print("Clearing existing data...")
    Note.query.delete()
    User.query.delete()

    print("Seeding users...")
    user1 = User(username="alice")
    user1.password_hash = "password123"

    user2 = User(username="bob")
    user2.password_hash = "password123"

    db.session.add_all([user1, user2])
    db.session.commit()

    print("Seeding notes...")
    notes = []
    for _ in range(8):
        notes.append(Note(title=fake.sentence(nb_words=4), content=fake.paragraph(), user_id=user1.id))
    for _ in range(4):
        notes.append(Note(title=fake.sentence(nb_words=4), content=fake.paragraph(), user_id=user2.id))

    db.session.add_all(notes)
    db.session.commit()
    print("Done seeding!")