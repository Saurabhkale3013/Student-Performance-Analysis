-- Average marks of students
SELECT name, (maths + science + english)/3 AS average_marks
FROM student_data;

-- Students with attendance above 80%
SELECT name, attendance
FROM student_data
WHERE attendance > 80;

-- Top performer
SELECT name
FROM student_data
ORDER BY (maths + science + english)/3 DESC
LIMIT 1;
