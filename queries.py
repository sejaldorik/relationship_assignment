from database import SessionLocal
from models import User, StudySession, Question, SessionQuestion

db = SessionLocal()


session_id = 1

questions = (
    db.query(Question)
    .join(SessionQuestion)
    .filter(SessionQuestion.session_id == session_id)
    .order_by(SessionQuestion.question_order)
    .all()
)

print("Questions in Session 1:")

for question in questions:
    print("-", question.question_text)



question_id = 2

sessions = (
    db.query(StudySession)
    .join(SessionQuestion)
    .filter(SessionQuestion.question_id == question_id)
    .all()
)

print("\nQuestion 2 appears in:")

for session in sessions:
    print("-", session.title)



print("\nDeleting User 1...")

user = db.query(User).filter(User.id == 1).first()

if user:
    db.delete(user)
    db.commit()
    print("User deleted successfully.")
else:
    print("User not found.")


print("\nRemaining Sessions:")

remaining_sessions = db.query(StudySession).all()

for session in remaining_sessions:
    print("-", session.title)

db.close()