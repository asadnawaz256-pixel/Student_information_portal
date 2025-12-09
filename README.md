# Student Information Portal

A web application built with Python and Flask for managing student information. This project demonstrates object-oriented programming, file handling, exception handling, and web development with Flask.

## Features

### Part A - Python Backend Logic

✅ **Data Handling & File Management**
- Store student information (name, roll_no, department, email) in JSON file
- Functions for:
  - Adding new students
  - Displaying all students
  - Searching students by roll number

✅ **Object-Oriented Design**
- `Student` class with attributes and methods:
  - `display_info()` - Display formatted student information
  - `update_email()` - Update student's email address
- Demonstration of creating multiple objects and calling methods

✅ **Exception Handling**
- Try/except blocks for missing files
- Invalid data handling
- Comprehensive error messages
- Comments and explanations throughout the code

### Part B - Flask Web App

✅ **Web Interface**
- `/` - Home page with welcome message and navigation links
- `/add` - Add new student form
- `/students` - View all students in a table format
- `/search` - Search student by roll number (Bonus feature)

✅ **Features**
- Beautiful, modern UI with responsive design
- Flash messages for user feedback
- Form validation
- Student not found handling

## Project Structure

```
student_portal/
│
├── app.py                 # Flask web application
├── student_backend.py     # Backend logic with Student class and functions
├── students.json          # JSON file for storing student data
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
├── templates/
│   ├── index.html        # Home page
│   ├── add.html         # Add student form
│   ├── students.html    # View all students
│   └── search.html      # Search student (bonus)
│
└── static/
    └── style.css        # Stylesheet for the web app
```

## Installation & Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Flask application:**
   ```bash
   python app.py
   ```

3. **Access the web application:**
   - Open your browser and navigate to: `http://localhost:5000`

## Usage

### Using the Web Interface

1. **Home Page (`/`)**: Navigate to see welcome message and links to all features
2. **Add Student (`/add`)**: Fill in the form with student details and submit
3. **View Students (`/students`)**: See all registered students in a table
4. **Search Student (`/search`)**: Enter a roll number to find a specific student

### Using the Backend Module

You can also use the backend functions directly in Python:

```python
from student_backend import Student, add_student, display_all_students, search_student_by_roll_no

# Create a Student object
student = Student("John Doe", "CS001", "Computer Science", "john@university.edu")

# Display student info
print(student.display_info())

# Update email
student.update_email("john.new@university.edu")

# Add student to JSON file
add_student("Jane Smith", "CS002", "Computer Science", "jane@university.edu")

# Display all students
all_students = display_all_students()
for s in all_students:
    print(s)

# Search for a student
found = search_student_by_roll_no("CS001")
if found:
    print(f"Found: {found['name']}")
```

### Running the Backend Demonstration

To see the backend demonstration:

```bash
python student_backend.py
```

This will:
- Create multiple Student objects
- Demonstrate the `display_info()` method
- Demonstrate the `update_email()` method
- Show file operations (add, display, search)

## Technical Details

### Student Class

The `Student` class includes:
- **Attributes**: name, roll_no, department, email
- **Methods**:
  - `display_info()`: Returns formatted string with student information
  - `update_email(new_email)`: Updates email with validation
  - `to_dict()`: Converts Student object to dictionary for JSON storage
  - `from_dict(data)`: Creates Student object from dictionary

### Exception Handling

The code includes comprehensive exception handling for:
- Missing JSON file (creates empty list)
- Invalid JSON format
- File read/write errors
- Missing or invalid data
- Duplicate roll numbers

### Data Storage

Student data is stored in `students.json` with the following structure:

```json
[
    {
        "name": "John Doe",
        "roll_no": "CS001",
        "department": "Computer Science",
        "email": "john@university.edu"
    }
]
```

## Requirements

- Python 3.7+
- Flask 3.0.0

## Author

Student Information Portal - Assignment Project

## License

This project is created for educational purposes.

