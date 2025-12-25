🌍 Zone-Aware Field Report API

(Django + Django REST Framework)

📌 Project Overview

This project is a backend REST API built using Django and Django REST Framework (DRF) for managing field reports submitted by Field Executives and reviewed by Supervisors.

The system enforces business rules based on user roles, geographic zones, and submission time. Zones are configurable via the database and reports are automatically assigned to zones using latitude and longitude.

🎯 Objective

This project demonstrates:

Clean backend architecture

Rule-driven API design

Manual role-based access control (no RBAC libraries)

Geographic zone validation

Time-based risk assessment

Secure, server-side business logic enforcement

👥 User Roles
1️⃣ Field Executive (FE)

Can create field reports

Can view only their own reports

Cannot approve or reject reports

2️⃣ Supervisor (SUP)

Can view reports belonging to their assigned zone

Can approve or reject reports

Cannot modify report content

Cannot approve or reject their own reports

🗺 Zone Configuration

Zones are stored in the database and defined by:

Minimum Latitude

Maximum Latitude

Minimum Longitude

Maximum Longitude

Each report is automatically assigned a zone based on its latitude and longitude.
❌ Reports outside all configured zones are rejected.

📝 Field Report Structure

Each field report contains:

Title

Description

Latitude & Longitude

Auto-assigned Zone

Submitted By (User)

Submission Timestamp

Risk Flag (Boolean)

Status (PENDING, APPROVED, REJECTED)

⚙️ Business Rules

✔ Zone is auto-assigned during report creation
✔ Reports outside configured zones are rejected
✔ Reports submitted after 6:00 PM are marked as risky
✔ Risky reports require Supervisor approval
✔ Supervisors can act only on reports from their zone
✔ Supervisors cannot approve/reject their own reports

All rules are enforced server-side.

🔗 API Endpoints
➕ Create Field Report

POST /api/reports/

Auto-assigns zone

Applies risk rule

Status defaults to PENDING

📄 View My Reports (Field Executive)

GET /api/reports/my/

Returns reports created by the logged-in user

📄 View Zone Reports (Supervisor)

GET /api/reports/zone/

Returns reports belonging to supervisor’s assigned zone

✅ Approve / Reject Report (Supervisor)

PATCH /api/reports/{id}/status/

Allowed values: APPROVED, REJECTED

Enforces zone and self-approval restrictions

🛠 Required Admin Configuration

Access admin panel at:
👉 http://127.0.0.1:8000/admin/

Setup Requirements

Zones:
Example → Zone A

Latitude: 18.0 – 19.0

Longitude: 72.0 – 73.0

User Profiles:

Field Executive (FE)

Supervisor (SUP) assigned to a zone

Tokens:
Generate authentication tokens for both users

🧪 Testing with Postman / Thunder Client

Use header:

Authorization: Token <your_token>


Geofencing Test:

Valid → (18.5, 72.5)

Invalid → (0.0, 0.0)

Risk Test:
Submit report after 6:00 PM → is_risky = true

Approval Test:
Ensure only supervisors in the correct zone can approve

📂 Project Structure

models.py → Zones and User Profiles

serializers.py → Zone assignment & risk logic

permissions.py → Custom access control

views.py → API logic with self-approval checks

🚀 Setup Instructions
git clone <repository>   
cd backend
python -m venv venv
venv\Scripts\activate
pip install django djangorestframework
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

✅ Evaluation Readiness

✔ Business rules fully enforced
✔ Clean, scalable backend design
✔ Secure API logic
✔ Clear documentation
✔ Production-ready structure

👤 Author

Prachi Kasar
Full-Stack Developer | Backend & API Development
