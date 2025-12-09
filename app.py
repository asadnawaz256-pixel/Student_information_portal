"""
Flask Web Application for Student Information Portal
This module creates a Flask web app with routes for managing student information.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import os
from student_backend import (
    add_student,
    display_all_students,
    search_student_by_roll_no,
    load_students
)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'  # Change this in production


@app.route('/')
def index():
    """
    Home page route.
    Displays welcome message and links to other pages.
    """
    return render_template('index.html')


@app.route('/add', methods=['GET', 'POST'])
def add():
    """
    Add student route.
    GET: Display form to add a new student
    POST: Process form submission and save student data
    """
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name', '').strip()
        roll_no = request.form.get('roll_no', '').strip()
        department = request.form.get('department', '').strip()
        email = request.form.get('email', '').strip()
        
        # Validate that all fields are provided
        if not all([name, roll_no, department, email]):
            flash('All fields are required!', 'error')
            return render_template('add.html')
        
        # Try to add the student
        if add_student(name, roll_no, department, email):
            flash(f'Student {name} (Roll No: {roll_no}) added successfully!', 'success')
            return redirect(url_for('students'))
        else:
            flash(f'Error: Student with roll number {roll_no} already exists or an error occurred.', 'error')
            return render_template('add.html')
    
    # GET request - show the form
    return render_template('add.html')


@app.route('/students')
def students():
    """
    View all students route.
    Displays all students in a table format.
    """
    try:
        all_students = display_all_students()
        return render_template('students.html', students=all_students)
    except Exception as e:
        flash(f'Error loading students: {e}', 'error')
        return render_template('students.html', students=[])


@app.route('/search', methods=['GET', 'POST'])
def search():
    """
    Search student by roll number route (Bonus feature).
    GET: Display search form
    POST: Display search results
    """
    if request.method == 'POST':
        roll_no = request.form.get('roll_no', '').strip()
        
        if not roll_no:
            flash('Please enter a roll number to search.', 'error')
            return render_template('search.html', student=None)
        
        student = search_student_by_roll_no(roll_no)
        
        if student:
            flash(f'Student found!', 'success')
            return render_template('search.html', student=student)
        else:
            flash(f'Student with roll number {roll_no} not found.', 'error')
            return render_template('search.html', student=None)
    
    # GET request - show search form
    return render_template('search.html', student=None)


if __name__ == '__main__':
    # Ensure students.json exists (create empty list if it doesn't)
    if not os.path.exists('students.json'):
        with open('students.json', 'w', encoding='utf-8') as f:
            import json
            json.dump([], f)
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)

