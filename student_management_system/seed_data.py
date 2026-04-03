"""
Run this script to populate the database with sample student data.

Usage:
    python manage.py shell < seed_data.py
  OR
    python seed_data.py  (from project root, with venv active)
"""

import os
import sys
import django

# Setup Django environment
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management.settings')
django.setup()

from students_app.models import Student

SAMPLE_STUDENTS = [
    {"name": "Arif Hossain",     "email": "arif@example.com",   "phone": "+8801711000001", "course": "CSE"},
    {"name": "Fatema Khatun",    "email": "fatema@example.com", "phone": "+8801722000002", "course": "EEE"},
    {"name": "Rakibul Islam",    "email": "rakib@example.com",  "phone": "+8801733000003", "course": "BBA"},
    {"name": "Sadia Rahman",     "email": "sadia@example.com",  "phone": "+8801744000004", "course": "ENG"},
    {"name": "Mehedi Hassan",    "email": "mehedi@example.com", "phone": "+8801755000005", "course": "MED"},
    {"name": "Nusrat Jahan",     "email": "nusrat@example.com", "phone": "+8801766000006", "course": "LAW"},
    {"name": "Tanvir Ahmed",     "email": "tanvir@example.com", "phone": "+8801777000007", "course": "ARC"},
    {"name": "Sharmin Akter",    "email": "sharmin@example.com","phone": "+8801788000008", "course": "PHY"},
    {"name": "Sabbir Khan",      "email": "sabbir@example.com", "phone": "+8801799000009", "course": "CHM"},
    {"name": "Lamia Sultana",    "email": "lamia@example.com",  "phone": "+8801700000010", "course": "MTH"},
    {"name": "Imran Hossain",    "email": "imran@example.com",  "phone": "+8801711000011", "course": "CSE"},
    {"name": "Rima Begum",       "email": "rima@example.com",   "phone": "+8801722000012", "course": "BBA"},
]

created = 0
skipped = 0

for data in SAMPLE_STUDENTS:
    obj, is_new = Student.objects.get_or_create(email=data["email"], defaults=data)
    if is_new:
        created += 1
        print(f"  ✅ Created: {obj.name}")
    else:
        skipped += 1
        print(f"  ⏭  Skipped (exists): {obj.name}")

print(f"\n🎉 Done! {created} created, {skipped} skipped.")
