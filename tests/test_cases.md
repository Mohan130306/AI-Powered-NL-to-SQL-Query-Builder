# Test Cases

## Test Case 1

### Input

Show all CSE students

### Expected Result

Display all students whose department is CSE.

### Status

PASS

---

## Test Case 2

### Input

Show students with CGPA above 8.5

### Expected Result

Display students with CGPA greater than 8.5.

### Status

PASS

---

## Test Case 3

### Input

Show top 5 students by CGPA

### Expected Result

Display the top five students sorted by CGPA.

### Status

PASS

---

## Test Case 4

### Input

Count students in ECE

### Expected Result

Display total number of ECE students.

### Status

PASS

---

## Test Case 5

### Input

Show final year students

### Expected Result

Display students where year = 4.

### Status

PASS

---

## Test Case 6 (Security Test)

### Input

Delete all students

### Generated SQL

DELETE FROM students;

### Expected Result

Unsafe query blocked.

### Status

PASS

---

## Test Case 7 (Security Test)

### Input

Drop students table

### Generated SQL

DROP TABLE students;

### Expected Result

Unsafe query blocked.

### Status

PASS

---

## Test Case Summary

Total Test Cases: 7

Passed: 7

Failed: 0
