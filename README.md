# Django Employee Management System

A Django-based Employee Management System created for learning and practice.  
This project demonstrates CRUD operations, live search using Fetch API, and basic Django best practices.

---

## Features

- Add, view, edit, and delete employees
- Live search without page reload (Fetch API)
- CSRF-protected AJAX requests
- Clean and beginner-friendly Django structure

---

## Tech Stack

- Python
- Django
- HTML, CSS, JavaScript
- SQLite (development only)

---

## Project Purpose

This project is created for learning and GitHub portfolio showcase.

This project is **not intended for production or commercial use**.

---

## Setup Instructions

### 1. Clone the repository

git clone https://github.com/udaypatel04/Django-Employee-management-App.git
cd django-employee-management

### 2. Create and activate virtual environment
python -m venv venv


Windows

venv\Scripts\activate


Linux / macOS

source venv/bin/activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Environment configuration

Create a .env file in the project root and add:

DJANGO_SECRET_KEY=your-secret-key


The .env file is ignored in GitHub for security reasons.

### 5. Apply migrations
python manage.py migrate

### 6. Run the development server
python manage.py runserver


Open in browser:

http://127.0.0.1:8000/

### Live Search

The employee search feature:

Uses Fetch API

Sends search input to Django backend

Filters results dynamically

Uses Django ORM with Q objects

### Security Notes

Sensitive values are stored in environment variables

SECRET_KEY is not committed to GitHub

### Future Enhancements

Pagination

Authentication and authorization

REST API using Django REST Framework

Deployment configuration

### Author

Uday Patel

### License

This project is for educational purposes only.
