# 🎓 Student Record Management System with Animated UI

A visually appealing web-based project developed using Python Django, designed to manage student data with style and interactivity. The system includes smooth animations, hover effects, and transitions built using HTML, CSS, and JavaScript, while the backend uses Django's Model-View-Template (MVT) architecture for CRUD operations.

## ✨ Key Features

- 🎓 **Add Student**: Animated input form with glowing borders and smooth transition effects
- 📋 **View Students**: Stylish table with hover animation and gradient headers
- ✏️ **Edit & Update**: Sliding form animation for updating existing student records
- ❌ **Delete Record**: Fade-out animation before removing a record
- 🌈 **Home Page Animation**: Animated background gradient with light motion effects for an engaging look

## 🛠️ Technology Stack

- **Frontend**: HTML, CSS (Internal), JavaScript (for animations)
- **Backend**: Python Django
- **Database**: SQLite

## 📦 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

This allows you to access the Django admin panel at `http://127.0.0.1:8000/admin/`

### Step 4: Run the Development Server

```bash
python manage.py runserver
```

### Step 5: Access the Application

Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

## 🎨 Special UI Elements

- **Animated gradient background**: Continuous color-shifting gradient with light motion effects
- **Button hover effects**: Smooth transitions with elevation changes
- **Modal popups**: Fade and slide animations for edit/delete operations
- **Responsive layout**: Mobile and desktop friendly design
- **Glowing input fields**: Focus states with glowing borders and shadows
- **Table hover effects**: Row highlighting with smooth transitions

## 📁 Project Structure

```
student_management_system/
├── manage.py
├── requirements.txt
├── student_management_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── students/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    └── templates/
        └── students/
            ├── base.html
            ├── home.html
            ├── add_student.html
            ├── view_students.html
            ├── edit_student.html
            └── delete_student.html
```

## 🚀 Usage

1. **Home Page**: Navigate to the home page to see the welcome screen with animated cards
2. **Add Student**: Click "Add Student" to create a new student record with animated form
3. **View Students**: View all students in a beautiful animated table
4. **Edit Student**: Click "Edit" on any student to update their information
5. **Delete Student**: Click "Delete" to remove a student record (with confirmation)

## 🎯 Features in Detail

### Home Page
- Animated welcome screen with gradient text
- Feature cards with floating animations
- Smooth navigation buttons

### Add Student Form
- Input fields with glowing focus effects
- Smooth slide-in animation
- Form validation

### View Students Table
- Gradient header with uppercase text
- Row hover effects with scale transformation
- Responsive design for mobile devices

### Edit/Delete Operations
- Sliding animations for edit forms
- Fade-out effects for delete confirmations
- Smooth transitions throughout

## 📝 Student Model Fields

- **Name**: Full name of the student
- **Roll Number**: Unique identifier for each student
- **Email**: Email address
- **Phone**: Contact number
- **Course**: Course name
- **Created At**: Timestamp of record creation
- **Updated At**: Timestamp of last update

## 🔧 Development

To make changes to the project:

1. Modify models in `students/models.py`
2. Update views in `students/views.py`
3. Customize templates in `students/templates/students/`
4. Run migrations after model changes: `python manage.py makemigrations && python manage.py migrate`

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Student Record Management System - Django Project

---

**Enjoy managing your student records with style! 🎉**


