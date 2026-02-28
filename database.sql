-- =========================================
-- SKILL GAP ANALYZER DATABASE (UPDATED)
-- =========================================

DROP TABLE IF EXISTS student_skills;
DROP TABLE IF EXISTS role_skills;
DROP TABLE IF EXISTS roles;
DROP TABLE IF EXISTS users;

-- =========================================
-- USERS TABLE
-- =========================================

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    career_objective INTEGER,
    year_of_study INTEGER
);

CREATE TABLE IF NOT EXISTS admin(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
);

INSERT INTO admin (username, password)
VALUES ('admin', 'admin123');

-- =========================================
-- ROLES TABLE
-- =========================================

CREATE TABLE roles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_name TEXT NOT NULL
);

-- =========================================
-- ROLE SKILLS TABLE
-- Includes Core + Role Specific Skills
-- =========================================

CREATE TABLE role_skills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_id INTEGER,
    skill_name TEXT,
    expected_level INTEGER,
    skill_type TEXT, -- 'Core' or 'Role-Specific'
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

-- =========================================
-- STUDENT SKILLS TABLE
-- =========================================

CREATE TABLE student_skills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role_id INTEGER,
    skill_name TEXT,
    student_level INTEGER,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

-- =========================================
-- INSERT ROLES
-- =========================================

INSERT INTO roles (id, role_name) VALUES
(1,'Software Developer'),
(2,'Web Developer'),
(3,'Data Analyst'),
(4,'Data Scientist'),
(5,'Cyber Security Analyst'),
(6,'Cloud Engineer'),
(7,'DevOps Engineer'),
(8,'Database Administrator'),
(9,'QA Tester'),
(10,'UI/UX Designer');


-- =========================================
-- 5 CORE SKILLS (FOR ALL ROLES)
-- =========================================
-- Core skills will be added to every role (role_id 1 to 10)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES

-- Role 1
(1,'Communication',8,'Core'),
(1,'Analytical Thinking',9,'Core'),
(1,'Problem Solving',9,'Core'),
(1,'Logical Reasoning',8,'Core'),
(1,'Technical Fundamentals',8,'Core'),

-- Role 2
(2,'Communication',8,'Core'),
(2,'Analytical Thinking',9,'Core'),
(2,'Problem Solving',9,'Core'),
(2,'Logical Reasoning',8,'Core'),
(2,'Technical Fundamentals',8,'Core'),

-- Role 3
(3,'Communication',8,'Core'),
(3,'Analytical Thinking',9,'Core'),
(3,'Problem Solving',9,'Core'),
(3,'Logical Reasoning',8,'Core'),
(3,'Technical Fundamentals',7,'Core'),

-- Role 4
(4,'Communication',8,'Core'),
(4,'Analytical Thinking',9,'Core'),
(4,'Problem Solving',9,'Core'),
(4,'Logical Reasoning',8,'Core'),
(4,'Technical Fundamentals',8,'Core'),

-- Role 5
(5,'Communication',8,'Core'),
(5,'Analytical Thinking',9,'Core'),
(5,'Problem Solving',9,'Core'),
(5,'Logical Reasoning',8,'Core'),
(5,'Technical Fundamentals',7,'Core'),

-- Role 6
(6,'Communication',8,'Core'),
(6,'Analytical Thinking',9,'Core'),
(6,'Problem Solving',9,'Core'),
(6,'Logical Reasoning',8,'Core'),
(6,'Technical Fundamentals',7,'Core'),

-- Role 7
(7,'Communication',8,'Core'),
(7,'Analytical Thinking',9,'Core'),
(7,'Problem Solving',9,'Core'),
(7,'Logical Reasoning',8,'Core'),
(7,'Technical Fundamentals',8,'Core'),

-- Role 8
(8,'Communication',8,'Core'),
(8,'Analytical Thinking',9,'Core'),
(8,'Problem Solving',9,'Core'),
(8,'Logical Reasoning',8,'Core'),
(8,'Technical Fundamentals',7,'Core'),

-- Role 9
(9,'Communication',8,'Core'),
(9,'Analytical Thinking',8,'Core'),
(9,'Problem Solving',8,'Core'),
(9,'Logical Reasoning',8,'Core'),
(9,'Technical Fundamentals',7,'Core'),

-- Role 10
(10,'Communication',8,'Core'),
(10,'Analytical Thinking',8,'Core'),
(10,'Problem Solving',8,'Core'),
(10,'Logical Reasoning',7,'Core'),
(10,'Technical Fundamentals',6,'Core');


-- =========================================
-- ROLE-SPECIFIC SKILLS
-- =========================================

-- SOFTWARE DEVELOPER (1)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(1,'Java/Python',9,'Role-Specific'),
(1,'Data Structures',9,'Role-Specific'),
(1,'OOP Concepts',8,'Role-Specific'),
(1,'SQL',8,'Role-Specific'),
(1,'REST APIs',7,'Role-Specific');

-- WEB DEVELOPER (2)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(2,'HTML',9,'Role-Specific'),
(2,'CSS',9,'Role-Specific'),
(2,'JavaScript',9,'Role-Specific'),
(2,'React/Angular',8,'Role-Specific'),
(2,'Responsive Design',8,'Role-Specific');

-- DATA ANALYST (3)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(3,'SQL',9,'Role-Specific'),
(3,'Excel',8,'Role-Specific'),
(3,'Python/R',8,'Role-Specific'),
(3,'Power BI/Tableau',8,'Role-Specific'),
(3,'Statistics',8,'Role-Specific');

-- DATA SCIENTIST (4)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(4,'Python',9,'Role-Specific'),
(4,'Machine Learning',9,'Role-Specific'),
(4,'Deep Learning',8,'Role-Specific'),
(4,'Pandas/NumPy',8,'Role-Specific'),
(4,'Data Visualization',8,'Role-Specific');

-- CYBER SECURITY ANALYST (5)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(5,'Networking',9,'Role-Specific'),
(5,'Linux',8,'Role-Specific'),
(5,'Ethical Hacking',8,'Role-Specific'),
(5,'Security Tools',8,'Role-Specific'),
(5,'Risk Assessment',8,'Role-Specific');

-- CLOUD ENGINEER (6)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(6,'AWS/Azure/GCP',9,'Role-Specific'),
(6,'Docker',8,'Role-Specific'),
(6,'Kubernetes',8,'Role-Specific'),
(6,'CI/CD',8,'Role-Specific'),
(6,'Linux',8,'Role-Specific');

-- DEVOPS ENGINEER (7)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(7,'Docker',9,'Role-Specific'),
(7,'Kubernetes',8,'Role-Specific'),
(7,'Jenkins',8,'Role-Specific'),
(7,'Shell Scripting',8,'Role-Specific'),
(7,'AWS',8,'Role-Specific');

-- DATABASE ADMINISTRATOR (8)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(8,'SQL',9,'Role-Specific'),
(8,'Database Design',9,'Role-Specific'),
(8,'Backup & Recovery',8,'Role-Specific'),
(8,'Performance Tuning',8,'Role-Specific'),
(8,'Security',8,'Role-Specific');

-- QA TESTER (9)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(9,'Manual Testing',8,'Role-Specific'),
(9,'Selenium',8,'Role-Specific'),
(9,'API Testing',7,'Role-Specific'),
(9,'Test Cases',8,'Role-Specific'),
(9,'Bug Reporting',8,'Role-Specific');

-- UI/UX DESIGNER (10)
INSERT INTO role_skills (role_id, skill_name, expected_level, skill_type) VALUES
(10,'Figma/Adobe XD',9,'Role-Specific'),
(10,'Wireframing',8,'Role-Specific'),
(10,'Prototyping',8,'Role-Specific'),
(10,'User Research',8,'Role-Specific'),
(10,'UX Principles',9,'Role-Specific');

-- =========================================
-- END OF UPDATED DATABASE
-- =========================================
