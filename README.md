Zone-Aware Field Report API (Django + DRF)
📌 Project Overview

This project is a backend REST API built using Django and Django REST Framework for managing field reports submitted by Field Executives and reviewed by Supervisors.

The system enforces business rules based on geographic zones, user roles, and submission time.
Zones are configurable via the database and reports are automatically assigned to zones based on latitude and longitude.

🎯 Objective

The objective of this project is to demonstrate:

Clean backend architecture

Rule-driven API design

Role-based access control (manual, no RBAC libraries)

Geographic zone handling

Time-based risk assessment

👥 User Roles
1️⃣ Field Executive

Can create field reports

Can view only their own reports

Cannot approve or reject reports

2️⃣ Supervisor

Can view reports belonging to their assigned zone

Can approve or reject reports

Cannot modify report content

Cannot approve or reject their own reports

🗺 Zone Configuration

Zones are stored in the database and defined using:

Minimum Latitude

Maximum Latitude

Minimum Longitude

Maximum Longitude

Each report is automatically assigned a zone based on its latitude and longitude at the time of creation.

❌ Reports outside all configured zones are rejected.

📝 Field Report Details

Each field report contains:

Title

Description

Latitude & Longitude

Auto-assigned Zone

Submitted By (User)

Submission Timestamp

Risk Flag (Boolean)

Status (Pending / Approved / Rejected)

⚙️ Business Rules Implemented

✔ Zone is automatically determined during report creation
✔ Reports outside any zone are rejected
✔ Reports submitted after 6:00 PM are marked as risky
✔ Risky reports require Supervisor approval
✔ Supervisors can act only on reports from their zone
✔ Supervisors cannot approve or reject their own reports

All business logic is enforced server-side.

🔗 API Endpoints
➕ Create Field Report

POST /api/reports/

Auto-assigns zone

Applies risk rule

Status defaults to PENDING

📄 View My Reports (Field Executive)

GET /api/reports/my/

Returns only reports submitted by logged-in user

📄 View Zone Reports (Supervisor)

GET /api/reports/zone/

Returns reports belonging to supervisor’s assigned zone

✅ Approve / Reject Report (Supervisor)

PATCH /api/reports/{id}/status/

Allowed values: APPROVED, REJECTED

Enforces zone restriction and self-approval rule

3. Required Configuration (Admin Panel)
To test the API, the following must be set up in http://127.0.0.1:8000/admin/:

Zones: Create a Zone (e.g., "Zone A") with Latitude 18.0 to 19.0 and Longitude 72.0 to 73.0.

Profiles:

Create a user with a Profile role FE (Field Engineer).

Create a user with a Profile role SUP (Supervisor) and assign them to Zone A.

Tokens: Generate an Auth Token for both users.

🧪 Testing with Postman
Use the Authorization header with the value Token <your_key>.

Test Geofencing: Submit a report at 18.5, 72.5 (Success) vs 0.0, 0.0 (Error).

Test Risk: Submit a report after 6:00 PM; verify is_risky becomes true.

Test Status: Try to approve a report; verify it only works for supervisors in that zone.

📂 Project Structure
models.py: Defines Zone boundaries and User Profiles.

serializers.py: Contains the core business logic for zone assignment and risk flags.

permissions.py: Custom security logic for zone-based access.

views.py: Thin controllers that enforce the self-approval restriction.

🚀 Setup Instructions
1️⃣ Clone Repository
git clone <repo-url>
cd backend

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install django djangorestframework

4️⃣ Apply Migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Create Superuser
python manage.py createsuperuser

6️⃣ Run Server
python manage.py runserver

🧪 Testing Instructions

Use Postman / Thunder Client

Create zones via Admin panel

Assign Supervisor to a zone

Test all business rule scenarios

✅ Evaluation Readiness

✔ Business rules fully implemented
✔ Clean and readable code
✔ Scalable design
✔ Proper error handling
✔ Clear documentation

👤 Author

Prachi Kasar
Full-Stack Developer | Backend & API Development

