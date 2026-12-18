# Django SMS Messaging App (IT 120)

A web application built with **Django** and **TextBee.dev** that allows users to compose and send SMS messages through an external REST API gateway. It validates user inputs, logs sending attempts to SQLite, handles common errors gracefully, and keeps API credentials secure via environment variables.

## Group Members and Responsibilities

| Member | Assigned Responsibilities |
| :--- | :--- |
| **Jachin E. Hilarion** | Django project setup, URL routing, views, TextBee.dev API integration, environment security configuration, GitHub repository management, and system demonstration |
| **Breanna Concha** | User interface design, HTML/CSS template layout, form validation, live character counter and preview features, testing documentation, and README review |

## Features

- **SMS Composition Form:** Accepts a recipient phone number and message body with CSRF protection enabled.
- **Recipient & Message Validation:** Enforces international phone number format (E.164, e.g., `+639171234567`) and prevents empty or overly long messages (up to 1,600 characters).
- **Live Character Counter & Preview:** Dynamically displays the current character count and previews the message text as you type.
- **TextBee.dev SMS Gateway Integration:** Sends SMS requests via HTTP `POST` using Python's `requests` library (selected as a free Philippines-compatible alternative to Twilio trials).
- **SMS History Logging (`SMSLog`):** Records every attempt (`Submitted (queued)` or `Failed`) in SQLite along with timestamps, provider batch IDs, and error messages.
- **Error Handling:** Gracefully handles missing/invalid credentials, rejected API responses, and network timeouts without exposing secrets.
- **Environment-Based Security:** Keeps API keys and device IDs out of version control using `.env`, `.env.example`, and `.gitignore`.

## Tech Stack & Dependencies

- **Backend:** Python, Django
- **SMS Provider:** [TextBee.dev](https://textbee.dev/) (REST API)
- **HTTP Client:** `requests`
- **Environment Management:** `python-dotenv`
- **Database:** SQLite (`db.sqlite3`)
- **Frontend:** HTML, CSS, JavaScript

## Project Structure

```text
django-sms-app/
├── sms_app/
│   ├── migrations/
│   ├── templates/sms_app/
│   │   └── send_sms.html
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── sms_project/
│   ├── settings.py
│   └── urls.py
├── .env.example
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
