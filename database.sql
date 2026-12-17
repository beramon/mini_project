-- Student Management System database
CREATE DATABASE IF NOT EXISTS student_management;
USE student_management;

CREATE TABLE IF NOT EXISTS Students (
    student_id  INT AUTO_INCREMENT PRIMARY KEY,
    full_name   VARCHAR(100) NOT NULL,
    email       VARCHAR(100) NOT NULL UNIQUE,
    major       VARCHAR(100) NOT NULL,
    year_level  INT NOT NULL CHECK (year_level BETWEEN 1 AND 4)
);

-- Sample data
INSERT INTO Students (full_name, email, major, year_level) VALUES
('Ali Karimov',      'ali.karimov@example.com',  'Computer Science', 1),
('Malika Yusupova',  'malika.yusupova@example.com', 'Economics',     2),
('Jasur Toshev',     'jasur.toshev@example.com', 'Business Administration', 3);
