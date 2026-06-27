-- =========================================
-- Users Table
-- =========================================

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

-- =========================================
-- Profile Table (One-to-One)
-- =========================================

CREATE TABLE profiles (
    id INTEGER PRIMARY KEY,
    user_id INTEGER UNIQUE,
    bio TEXT,
    college VARCHAR(100),
    FOREIGN KEY(user_id) REFERENCES users(id)
);

-- =========================================
-- Sessions Table (One-to-Many)
-- =========================================

CREATE TABLE sessions (
    id INTEGER PRIMARY KEY,
    title VARCHAR(100),
    user_id INTEGER,
    FOREIGN KEY(user_id) REFERENCES users(id)
);

-- =========================================
-- Questions Table
-- =========================================

CREATE TABLE questions (
    id INTEGER PRIMARY KEY,
    question_text TEXT
);

-- =========================================
-- Roles Table
-- =========================================

CREATE TABLE roles (
    id INTEGER PRIMARY KEY,
    role_name VARCHAR(50)
);

-- =========================================
-- User Roles (Many-to-Many)
-- =========================================

CREATE TABLE user_roles (
    user_id INTEGER,
    role_id INTEGER,

    PRIMARY KEY(user_id, role_id),

    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(role_id) REFERENCES roles(id)
);

-- =========================================
-- Session Questions (Association Table)
-- =========================================

CREATE TABLE session_questions (
    session_id INTEGER,
    question_id INTEGER,
    question_order INTEGER,

    PRIMARY KEY(session_id, question_id),

    FOREIGN KEY(session_id) REFERENCES sessions(id),
    FOREIGN KEY(question_id) REFERENCES questions(id)
);

-- =========================================
-- Sample Data
-- =========================================

INSERT INTO users VALUES
(1,'Rahul','rahul@gmail.com'),
(2,'Priya','priya@gmail.com');

INSERT INTO profiles VALUES
(1,1,'Python Learner','ABC College'),
(2,2,'Database Enthusiast','XYZ College');

INSERT INTO sessions VALUES
(1,'Python Basics',1),
(2,'SQL Practice',1),
(3,'DBMS Revision',2);

INSERT INTO questions VALUES
(1,'What is Python?'),
(2,'Explain SQL JOIN.'),
(3,'What is Primary Key?');

INSERT INTO roles VALUES
(1,'Admin'),
(2,'Student');

INSERT INTO user_roles VALUES
(1,1),
(1,2),
(2,2);

INSERT INTO session_questions VALUES
(1,1,1),
(1,2,2),
(2,2,1),
(3,3,1);