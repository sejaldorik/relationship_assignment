from database import SessionLocal
from models import (
    User,
    Profile,
    StudySession,
    Question,
    Role,
    SessionQuestion
)

db = SessionLocal()

user1 = User(
    name="Riya",
    email="Riya@gmail.com"
)

user2 = User(
    name="Mahesh",
    email="Mahesh@gmail.com"
)

db.add_all([user1, user2])
db.commit()

profile1 = Profile(
    user_id=user1.id,
    bio="Python Learner",
    college="ABC College"
)

profile2 = Profile(
    user_id=user2.id,
    bio="Database Enthusiast",
    college="XYZ College"
)

db.add_all([profile1, profile2])
db.commit()

session1 = StudySession(
    title="Python Basics",
    user_id=user1.id
)

session2 = StudySession(
    title="SQL Practice",
    user_id=user1.id
)

session3 = StudySession(
    title="DBMS Revision",
    user_id=user2.id
)

db.add_all([session1, session2, session3])
db.commit()

question1 = Question(
    question_text="What is Python?"
)

question2 = Question(
    question_text="Explain SQL JOIN."
)

question3 = Question(
    question_text="What is Primary Key?"
)

db.add_all([question1, question2, question3])
db.commit()

role1 = Role(role_name="Admin")
role2 = Role(role_name="Student")

db.add_all([role1, role2])
db.commit()

# Assign Roles
user1.roles.append(role1)
user1.roles.append(role2)
user2.roles.append(role2)

db.commit()

sq1 = SessionQuestion(
    session=session1,
    question=question1,
    question_order=1
)

sq2 = SessionQuestion(
    session=session1,
    question=question2,
    question_order=2
)

sq3 = SessionQuestion(
    session=session2,
    question=question2,
    question_order=1
)

sq4 = SessionQuestion(
    session=session3,
    question=question3,
    question_order=1
)

db.add_all([sq1, sq2, sq3, sq4])
db.commit()

print("Sample data inserted successfully!")