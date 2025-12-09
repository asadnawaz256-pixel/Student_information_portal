"""
Student Information Portal - Backend Logic
This module handles student data management using JSON file storage
and provides object-oriented Student class with methods.
"""

import json
import os
from typing import List, Dict, Optional


class Student:
    """
    Student class representing a student with their information.
    
    Attributes:
        name (str): Student's full name
        roll_no (str): Student's roll number (unique identifier)
        department (str): Student's department
        email (str): Student's email address
    """
    
    def __init__(self, name: str, roll_no: str, department: str, email: str):
        """
        Initialize a Student object.
        
        Args:
            name: Student's full name
            roll_no: Student's roll number
            department: Student's department
            email: Student's email address
        """
        self.name = name
        self.roll_no = roll_no
        self.department = department
        self.email = email
    
    def display_info(self) -> str:
        """
        Display student information in a formatted string.
        
        Returns:
            Formatted string containing all student information
        """
        info = f"""
        Student Information:
        --------------------
        Name: {self.name}
        Roll Number: {self.roll_no}
        Department: {self.department}
        Email: {self.email}
        --------------------
        """
        return info
    
    def update_email(self, new_email: str) -> bool:
        """
        Update the student's email address.
        
        Args:
            new_email: New email address to set
            
        Returns:
            True if email was updated successfully, False otherwise
        """
        if self._validate_email(new_email):
            self.email = new_email
            return True
        return False
    
    def _validate_email(self, email: str) -> bool:
        """
        Basic email validation.
        
        Args:
            email: Email address to validate
            
        Returns:
            True if email format is valid, False otherwise
        """
        return '@' in email and '.' in email.split('@')[1]
    
    def to_dict(self) -> Dict:
        """
        Convert Student object to dictionary for JSON storage.
        
        Returns:
            Dictionary representation of the student
        """
        return {
            'name': self.name,
            'roll_no': self.roll_no,
            'department': self.department,
            'email': self.email
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Student':
        """
        Create Student object from dictionary.
        
        Args:
            data: Dictionary containing student information
            
        Returns:
            Student object
        """
        return cls(
            name=data['name'],
            roll_no=data['roll_no'],
            department=data['department'],
            email=data['email']
        )


# File path for storing student data
STUDENTS_FILE = 'students.json'


def load_students() -> List[Dict]:
    """
    Load all students from JSON file.
    
    Returns:
        List of student dictionaries. Returns empty list if file doesn't exist or is invalid.
    """
    try:
        if os.path.exists(STUDENTS_FILE):
            with open(STUDENTS_FILE, 'r', encoding='utf-8') as file:
                data = json.load(file)
                # Validate that data is a list
                if isinstance(data, list):
                    return data
                else:
                    print("Warning: Invalid data format in JSON file. Expected a list.")
                    return []
        else:
            # File doesn't exist, return empty list
            return []
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in {STUDENTS_FILE}. {e}")
        return []
    except Exception as e:
        print(f"Error loading students: {e}")
        return []


def save_students(students: List[Dict]) -> bool:
    """
    Save list of students to JSON file.
    
    Args:
        students: List of student dictionaries to save
        
    Returns:
        True if save was successful, False otherwise
    """
    try:
        with open(STUDENTS_FILE, 'w', encoding='utf-8') as file:
            json.dump(students, file, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving students: {e}")
        return False


def add_student(name: str, roll_no: str, department: str, email: str) -> bool:
    """
    Add a new student to the JSON file.
    
    Args:
        name: Student's full name
        roll_no: Student's roll number (must be unique)
        department: Student's department
        email: Student's email address
        
    Returns:
        True if student was added successfully, False if roll_no already exists or error occurred
    """
    try:
        # Validate input data
        if not all([name.strip(), roll_no.strip(), department.strip(), email.strip()]):
            print("Error: All fields are required.")
            return False
        
        # Load existing students
        students = load_students()
        
        # Check if roll_no already exists
        for student in students:
            if student.get('roll_no') == roll_no:
                print(f"Error: Student with roll number {roll_no} already exists.")
                return False
        
        # Create new student dictionary
        new_student = {
            'name': name.strip(),
            'roll_no': roll_no.strip(),
            'department': department.strip(),
            'email': email.strip()
        }
        
        # Add to list and save
        students.append(new_student)
        return save_students(students)
        
    except Exception as e:
        print(f"Error adding student: {e}")
        return False


def display_all_students() -> List[Dict]:
    """
    Display all students from the JSON file.
    
    Returns:
        List of all student dictionaries
    """
    try:
        students = load_students()
        return students
    except Exception as e:
        print(f"Error displaying students: {e}")
        return []


def search_student_by_roll_no(roll_no: str) -> Optional[Dict]:
    """
    Search for a student by their roll number.
    
    Args:
        roll_no: Roll number to search for
        
    Returns:
        Student dictionary if found, None otherwise
    """
    try:
        students = load_students()
        for student in students:
            if student.get('roll_no') == roll_no.strip():
                return student
        return None
    except Exception as e:
        print(f"Error searching for student: {e}")
        return None


# Demonstration of Student class usage
if __name__ == "__main__":
    print("=" * 50)
    print("Student Class Demonstration")
    print("=" * 50)
    
    # Create multiple Student objects
    student1 = Student("John Doe", "CS001", "Computer Science", "john.doe@university.edu")
    student2 = Student("Jane Smith", "CS002", "Computer Science", "jane.smith@university.edu")
    student3 = Student("Bob Johnson", "EE001", "Electrical Engineering", "bob.johnson@university.edu")
    
    # Display information using display_info() method
    print("\n1. Displaying student information:")
    print(student1.display_info())
    print(student2.display_info())
    
    # Update email using update_email() method
    print("\n2. Updating email address:")
    print(f"Original email: {student1.email}")
    if student1.update_email("john.doe.new@university.edu"):
        print(f"Updated email: {student1.email}")
    else:
        print("Email update failed.")
    
    # Demonstrate creating objects and calling methods
    print("\n3. Creating and manipulating Student objects:")
    students_list = [student1, student2, student3]
    for student in students_list:
        print(f"Student: {student.name} ({student.roll_no})")
        print(f"Department: {student.department}")
        print(f"Email: {student.email}\n")
    
    print("=" * 50)
    print("Backend functions demonstration")
    print("=" * 50)
    
    # Demonstrate file operations
    print("\n4. Testing file operations:")
    
    # Add students using backend functions
    print("\nAdding students...")
    add_student("Alice Brown", "CS003", "Computer Science", "alice.brown@university.edu")
    add_student("Charlie Wilson", "ME001", "Mechanical Engineering", "charlie.wilson@university.edu")
    
    # Display all students
    print("\nAll students in database:")
    all_students = display_all_students()
    for student in all_students:
        print(f"  - {student['name']} ({student['roll_no']}) - {student['department']}")
    
    # Search for a student
    print("\nSearching for student with roll_no 'CS001':")
    found_student = search_student_by_roll_no("CS001")
    if found_student:
        print(f"Found: {found_student['name']} - {found_student['email']}")
    else:
        print("Student not found.")
    
    print("\n" + "=" * 50)

