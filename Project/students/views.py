from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.utils import timezone
import re
from .models import Student

def home(request):
    """Home page with animated welcome screen"""
    return render(request, 'students/home.html')

def validate_phone(phone):
    """Validate phone number - should be 10 digits"""
    # Remove spaces, dashes, and other characters
    phone_clean = re.sub(r'[\s\-\(\)]', '', phone)
    # Check if it's all digits and has 10 digits
    if not phone_clean.isdigit():
        return False, "Phone number should contain only digits"
    if len(phone_clean) != 10:
        return False, "Phone number must be exactly 10 digits"
    return True, phone_clean

def validate_email_format(email):
    """Validate email format"""
    try:
        validate_email(email)
        return True, email
    except ValidationError:
        return False, "Please enter a valid email address"

def check_duplicate_student(name, roll_number, email, phone, course, exclude_id=None):
    """Check if a student with exact same details already exists (excluding deleted records)"""
    query = Student.objects.filter(
        name__iexact=name,
        roll_number=roll_number,
        email__iexact=email,
        phone=phone,
        course__iexact=course,
        is_deleted=False
    )
    if exclude_id:
        query = query.exclude(id=exclude_id)
    return query.exists()

def add_student(request):
    """Add a new student"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        roll_number = request.POST.get('roll_number', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        course = request.POST.get('course', '').strip()
        
        # Validate name
        if not name or len(name) < 2:
            messages.error(request, 'Name must be at least 2 characters long!')
            return redirect('add_student')
        
        # Check if name contains any digits
        if any(char.isdigit() for char in name):
            messages.error(request, 'Name cannot contain numbers/digits!')
            return redirect('add_student')
        
        # Validate roll number
        if not roll_number:
            messages.error(request, 'Roll number is required!')
            return redirect('add_student')
        
        # Validate roll number is 1-4 digits (1 to 9999)
        if not roll_number.isdigit():
            messages.error(request, 'Roll number must contain only digits!')
            return redirect('add_student')
        
        if len(roll_number) < 1 or len(roll_number) > 4:
            messages.error(request, 'Roll number must be between 1 and 9999 (1-4 digits)!')
            return redirect('add_student')
        
        roll_num_int = int(roll_number)
        if roll_num_int < 1 or roll_num_int > 9999:
            messages.error(request, 'Roll number must be between 1 and 9999!')
            return redirect('add_student')
        
        # Check if roll number already exists (excluding deleted records)
        if Student.objects.filter(roll_number=roll_number, is_deleted=False).exists():
            messages.error(request, 'Roll number already exists!')
            return redirect('add_student')
        
        # Validate email (optional field)
        email_result = email.strip() if email else None
        if email_result:  # Only validate if email is provided
            email_valid, email_result = validate_email_format(email_result)
            if not email_valid:
                messages.error(request, email_result)
                return redirect('add_student')
            
            # Check if email already exists (excluding deleted records)
            if Student.objects.filter(email__iexact=email_result, is_deleted=False).exists():
                messages.error(request, 'Email address already exists!')
                return redirect('add_student')
        
        # Validate phone
        phone_valid, phone_result = validate_phone(phone)
        if not phone_valid:
            messages.error(request, phone_result)
            return redirect('add_student')
        
        # Check if phone already exists (excluding deleted records)
        if Student.objects.filter(phone=phone_result, is_deleted=False).exists():
            messages.error(request, 'Phone number already exists!')
            return redirect('add_student')
        
        # Validate course
        if not course or len(course) < 2:
            messages.error(request, 'Course name must be at least 2 characters long!')
            return redirect('add_student')
        
        # Validate fees
        fees = request.POST.get('fees', '0').strip()
        if not fees:
            fees = '0'
        try:
            fees_decimal = float(fees)
            if fees_decimal < 0:
                messages.error(request, 'Fees cannot be negative!')
                return redirect('add_student')
            if fees_decimal > 99999999.99:
                messages.error(request, 'Fees amount is too large! Maximum is 99,999,999.99')
                return redirect('add_student')
        except ValueError:
            messages.error(request, 'Fees must be a valid number!')
            return redirect('add_student')
        
        # Check for duplicate student (all fields same)
        if check_duplicate_student(name, roll_number, email_result, phone_result, course):
            messages.error(request, 'This student record already exists! All details match an existing record.')
            return redirect('add_student')
        
        Student.objects.create(
            name=name,
            roll_number=roll_number,
            email=email_result,
            phone=phone_result,
            course=course,
            fees=fees_decimal
        )
        messages.success(request, 'Student added successfully!')
        return redirect('view_students')
    
    return render(request, 'students/add_student.html')

def view_students(request):
    """View all students with sequential display numbers, sorted by roll number"""
    students = Student.objects.filter(is_deleted=False)
    # Sort by roll number (numeric sorting)
    students_sorted = sorted(students, key=lambda x: int(x.roll_number) if x.roll_number.isdigit() else 99999)
    # Add sequential display number (starts from 1)
    students_with_number = []
    for idx, student in enumerate(students_sorted, start=1):
        students_with_number.append({
            'student': student,
            'display_id': idx
        })
    return render(request, 'students/view_students.html', {'students_data': students_with_number})

def edit_student(request, id):
    """Edit an existing student"""
    student = get_object_or_404(Student, id=id, is_deleted=False)
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        roll_number = request.POST.get('roll_number', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        course = request.POST.get('course', '').strip()
        
        # Validate name
        if not name or len(name) < 2:
            messages.error(request, 'Name must be at least 2 characters long!')
            return redirect('edit_student', id=id)
        
        # Check if name contains any digits
        if any(char.isdigit() for char in name):
            messages.error(request, 'Name cannot contain numbers/digits!')
            return redirect('edit_student', id=id)
        
        # Validate roll number
        if not roll_number:
            messages.error(request, 'Roll number is required!')
            return redirect('edit_student', id=id)
        
        # Validate roll number is 1-4 digits (1 to 9999)
        if not roll_number.isdigit():
            messages.error(request, 'Roll number must contain only digits!')
            return redirect('edit_student', id=id)
        
        if len(roll_number) < 1 or len(roll_number) > 4:
            messages.error(request, 'Roll number must be between 1 and 9999 (1-4 digits)!')
            return redirect('edit_student', id=id)
        
        roll_num_int = int(roll_number)
        if roll_num_int < 1 or roll_num_int > 9999:
            messages.error(request, 'Roll number must be between 1 and 9999!')
            return redirect('edit_student', id=id)
        
        # Check if roll number already exists (excluding current student and deleted records)
        if Student.objects.filter(roll_number=roll_number, is_deleted=False).exclude(id=student.id).exists():
            messages.error(request, 'Roll number already exists!')
            return redirect('edit_student', id=id)
        
        # Validate email (optional field)
        email_result = email.strip() if email else None
        if email_result:  # Only validate if email is provided
            email_valid, email_result = validate_email_format(email_result)
            if not email_valid:
                messages.error(request, email_result)
                return redirect('edit_student', id=id)
            
            # Check if email already exists (excluding current student and deleted records)
            if Student.objects.filter(email__iexact=email_result, is_deleted=False).exclude(id=student.id).exists():
                messages.error(request, 'Email address already exists!')
                return redirect('edit_student', id=id)
        
        # Validate phone
        phone_valid, phone_result = validate_phone(phone)
        if not phone_valid:
            messages.error(request, phone_result)
            return redirect('edit_student', id=id)
        
        # Check if phone already exists (excluding current student and deleted records)
        if Student.objects.filter(phone=phone_result, is_deleted=False).exclude(id=student.id).exists():
            messages.error(request, 'Phone number already exists!')
            return redirect('edit_student', id=id)
        
        # Validate course
        if not course or len(course) < 2:
            messages.error(request, 'Course name must be at least 2 characters long!')
            return redirect('edit_student', id=id)
        
        # Validate fees
        fees = request.POST.get('fees', '0').strip()
        if not fees:
            fees = '0'
        try:
            fees_decimal = float(fees)
            if fees_decimal < 0:
                messages.error(request, 'Fees cannot be negative!')
                return redirect('edit_student', id=id)
            if fees_decimal > 99999999.99:
                messages.error(request, 'Fees amount is too large! Maximum is 99,999,999.99')
                return redirect('edit_student', id=id)
        except ValueError:
            messages.error(request, 'Fees must be a valid number!')
            return redirect('edit_student', id=id)
        
        # Check for duplicate student (all fields same, excluding current)
        if check_duplicate_student(name, roll_number, email_result, phone_result, course, exclude_id=student.id):
            messages.error(request, 'This student record already exists! All details match another existing record.')
            return redirect('edit_student', id=id)
        
        student.name = name
        student.roll_number = roll_number
        student.email = email_result
        student.phone = phone_result
        student.course = course
        student.fees = fees_decimal
        
        student.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('view_students')
    
    return render(request, 'students/edit_student.html', {'student': student})

def reorder_student_ids():
    """Reorder student IDs sequentially starting from 1"""
    from django.db import connection, transaction
    
    students = list(Student.objects.all().order_by('id'))
    if not students:
        # Reset sequence if no students
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'students_student'")
        return
    
    # Use transaction to ensure data integrity
    with transaction.atomic():
        # Create a temporary table to store new IDs
        with connection.cursor() as cursor:
            # Get all current IDs
            current_ids = [s.id for s in students]
            
            # Update IDs sequentially using a temporary mapping
            for new_id, student in enumerate(students, start=1):
                old_id = student.id
                if old_id != new_id:
                    # First, set ID to a temporary high value to avoid conflicts
                    temp_id = 999999 + new_id
                    cursor.execute("""
                        UPDATE students_student 
                        SET id = ? 
                        WHERE id = ?
                    """, [temp_id, old_id])
            
            # Now set to final sequential IDs
            for new_id, student in enumerate(students, start=1):
                temp_id = 999999 + new_id
                cursor.execute("""
                    UPDATE students_student 
                    SET id = ? 
                    WHERE id = ?
                """, [new_id, temp_id])
            
            # Reset SQLite sequence to match the highest ID
            max_id = len(students)
            cursor.execute("""
                DELETE FROM sqlite_sequence WHERE name = 'students_student'
            """)
            if max_id > 0:
                cursor.execute("""
                    INSERT INTO sqlite_sequence (name, seq) 
                    VALUES ('students_student', ?)
                """, [max_id])

def delete_student(request, id):
    """Mark a student as deleted (soft delete)"""
    student = get_object_or_404(Student, id=id, is_deleted=False)
    if request.method == 'POST':
        student.is_deleted = True
        student.deleted_at = timezone.now()
        student.save()
        messages.success(request, 'Student deleted successfully!')
        return redirect('view_students')
    return render(request, 'students/delete_student.html', {'student': student})

def view_deleted_students(request):
    """View all deleted students"""
    deleted_students = Student.objects.filter(is_deleted=True).order_by('-deleted_at')
    # Sort by roll number (numeric sorting)
    students_sorted = sorted(deleted_students, key=lambda x: int(x.roll_number) if x.roll_number.isdigit() else 99999)
    # Add sequential display number (starts from 1)
    students_with_number = []
    for idx, student in enumerate(students_sorted, start=1):
        students_with_number.append({
            'student': student,
            'display_id': idx
        })
    return render(request, 'students/view_deleted_students.html', {'students_data': students_with_number})

def permanent_delete_student(request, id):
    """Permanently delete a student from database"""
    student = get_object_or_404(Student, id=id, is_deleted=True)
    if request.method == 'POST':
        student_name = student.name
        student.delete()
        messages.success(request, f'Student "{student_name}" has been permanently deleted!')
        return redirect('view_deleted_students')
    return redirect('view_deleted_students')

