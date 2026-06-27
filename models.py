from sqlalchemy import Column, Integer, String, Text, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True)
)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)

    sessions = relationship(
        "StudySession",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    profile = relationship(
        "Profile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )

    roles = relationship(
        "Role",
        secondary=user_roles,
        back_populates="users"
    )


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    bio = Column(Text)
    college = Column(String(100))

    user = relationship("User", back_populates="profile")


class StudySession(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User", back_populates="sessions")

    session_questions = relationship(
        "SessionQuestion",
        back_populates="session",
        cascade="all, delete-orphan"
    )


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True)
    question_text = Column(Text)

    session_questions = relationship(
        "SessionQuestion",
        back_populates="question"
    )


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    role_name = Column(String(50), unique=True)

    users = relationship(
        "User",
        secondary=user_roles,
        back_populates="roles"
    )

class SessionQuestion(Base):
    __tablename__ = "session_questions"

    session_id = Column(
        Integer,
        ForeignKey("sessions.id"),
        primary_key=True
    )

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        primary_key=True
    )

    question_order = Column(Integer)

    session = relationship(
        "StudySession",
        back_populates="session_questions"
    )

    question = relationship(
        "Question",
        back_populates="session_questions"
    )