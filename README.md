# Hospital Management System

A web-based Hospital Management System developed using Django and PostgreSQL. This project helps manage hospital operations, including patients, doctors, departments, appointments, prescriptions, billing, and staff.

## Features

- **Dashboard:** View hospital statistics and recent records.
- **Patient Management:** Add, view, update, and delete patient records.
- **Doctor Management:** Manage doctor details and specializations.
- **Department Management:** Manage hospital departments.
- **Appointment Management:** Schedule and manage patient appointments.
- **Prescription Management:** Maintain prescriptions and medical instructions.
- **Billing Management:** Manage bills and payment statuses.
- **Staff Management:** Manage hospital staff information.
- **Authentication:** Login system with admin-only access to management features.

## Technologies Used

- Python
- Django
- PostgreSQL
- HTML
- CSS
- Bootstrap (if used in the project)

## Project Structure

```text
HospitalManagementSystem/
│
├── config/
├── hospital/
├── templates/
│   ├── hospital/
│   └── registration/
├── static/
│   └── css/
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd HospitalManagementSystem
```

### 2. Create a virtual environment

```bash
python -m venv myenv
```

### 3. Activate the virtual environment

Windows CMD:

```bash
myenv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root by copying `.env.example`.

Add your own Django secret key and PostgreSQL database credentials to `.env`.

### 6. Create the PostgreSQL database

Create a PostgreSQL database named:

```text
hospital_db
```

Update the database credentials in your `.env` file.

### 7. Apply migrations

```bash
python manage.py migrate
```

### 8. Create an admin account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 9. Run the development server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Security

- Do not upload your `.env` file.
- Keep your Django secret key and database password private.
- Use `DEBUG=False` and configure secure settings before production deployment.

## Author

Sumit Mallappa Madhale

Computer Science and Engineering