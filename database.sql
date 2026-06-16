CREATE DATABASE IF NOT EXISTS student_db;
USE student_db;
CREATE TABLE IF NOT EXISTS students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  department VARCHAR(100) NOT NULL,
  age INT NOT NULL
);
INSERT INTO
  students (name, department, age)
VALUES
  ('Sivadharshini', 'CSE', 21),
  ('Arun', 'IT', 22),
  ('Priya', 'ECE', 20);