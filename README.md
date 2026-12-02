# Student Record and Academic Management System – Unit 3

**Project:** Modular Programming and Persistent Data Management  
**Student:** Madhura Amit Upadhye   
**PRN:** 2126UDSF1102 
**Department:** Artificial Intelligence and Data Science (AI & DS)  
**Language:** Python 3.x

## Overview
This project extends the Student Record Management System using reusable functions, JSON file handling, built-in Python functions, and exception handling. Student records are saved locally so they can be loaded again when the program restarts.

## Features
- Add, search, update, and delete student records
- Calculate average marks and sample grades
- Generate student and department-wise reports
- Save records in `students.json`
- Load previously saved records at startup
- Validate marks and attendance from 0 to 100
- Handle missing files, invalid JSON, and common file errors
- Menu-driven console interface

## Files
- `student_record_unit3.py` – Complete Python source code
- `Assignment_Unit_3_Solved.pdf` – Project documentation
- `students.json` – Created automatically when records are saved

## Requirements
- Python 3.x
- No external Python packages are required; the program uses Python's built-in `json` and `pathlib` modules

## How to Run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python student_record_unit3.py
   ```

4. Use the menu to manage student records.
5. Select `0` to save the records and exit.

## Data Storage
The program creates and updates `students.json` in the same folder as the Python program. Keep this file in the repository folder if you want to retain the saved records locally. Do not delete it if you need the saved student data.

## Notes
- The program is designed as a small educational console application.
- The grade bands are sample bands because the assignment brief does not specify an official grading scale. Replace them if your instructor provides one.

## Student Details
- **Name:** Madhura Amit Upadhye
- **PRN:** 2126UDSF1102
- **Department:** AI & DS
