# 🎓 Student Management System
A beginner-friendly Django project demonstrating Forms, CRUD Operations, and Template Inheritance.

---

## 🚀 Quick Setup (Step by Step)

### 1. Create & Activate Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. (Optional) Create Admin Superuser
```bash
python manage.py createsuperuser
```

### 5. Run the Development Server
```bash
python manage.py runserver
```

### 6. Open in Browser
```
Main App:  http://127.0.0.1:8000/
Admin:     http://127.0.0.1:8000/admin/
```

---

## 📁 Project Structure

```
student_management_system/
│
├── manage.py
├── requirements.txt
│
├── student_management/          # Django project config
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── students_app/                # Main application
    ├── migrations/
    ├── templates/
    │   └── students/
    │       ├── base.html              ← Template Inheritance base
    │       ├── student_list.html      ← List all students
    │       ├── student_detail.html    ← View one student
    │       ├── student_form.html      ← Add / Edit form
    │       └── student_confirm_delete.html
    ├── static/
    │   └── css/
    │       └── style.css
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py        ← ModelForm with custom validation
    ├── models.py       ← Student model
    ├── urls.py         ← URL patterns
    └── views.py        ← Class-Based Views (CBVs)
```

---

## 🔗 URL Routes

| URL                          | View                  | Description              |
|------------------------------|-----------------------|--------------------------|
| `/`                          | StudentListView       | List all students        |
| `/student/add/`              | StudentCreateView     | Register new student     |
| `/student/<id>/`             | StudentDetailView     | View student details     |
| `/student/<id>/edit/`        | StudentUpdateView     | Edit student info        |
| `/student/<id>/delete/`      | StudentDeleteView     | Delete student           |
| `/admin/`                    | Django Admin          | Admin dashboard          |

---

## ✨ Key Features

- ✅ Full CRUD (Create, Read, Update, Delete)
- ✅ Django Model Forms with custom validation
- ✅ Class-Based Views (ListView, DetailView, CreateView, UpdateView, DeleteView)
- ✅ Template Inheritance via `base.html`
- ✅ Django Messages Framework (success/error feedback)
- ✅ Search & Course Filter on list page
- ✅ Pagination (10 students per page)
- ✅ SQLite database (zero config)
- ✅ Responsive CSS design

---

## 📚 Learning Concepts Covered

| Concept                    | Where to Find It                     |
|----------------------------|--------------------------------------|
| HTML Forms & Validation    | `student_form.html`, `forms.py`      |
| Django Model Forms         | `forms.py`                           |
| Class-Based Views          | `views.py`                           |
| Template Inheritance       | `base.html` + all other templates    |
| Template Blocks            | `{% block content %}` in templates   |
| Messages Framework         | `views.py` + `base.html`             |
| GET & POST Handling        | `StudentCreateView`, `StudentUpdateView` |
| DELETE via POST            | `StudentDeleteView`                  |
| ORM Queries                | `StudentListView.get_queryset()`     |
