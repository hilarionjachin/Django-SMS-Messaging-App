# Django SMS Messaging App (IT 120)

A web application built with **Django** and **TextBee.dev** that sends SMS messages, validates user input, logs submission history to SQLite, and handles gateway errors gracefully.

## Features

- **Recipient & Message Validation:** Enforces international phone number format (E.164, e.g., `+639171234567`) and non-empty message checks (up to 1600 characters).
- **Live Character Counter & Preview:** Updates the character count and message preview in real time as you type.
- **SMS Gateway Integration:** Sends SMS requests to [TextBee.dev](https://textbee.dev/) using Python's `requests` library.
- **SMS History Logging:** Stores every attempt (`Submitted (queued)` or `Failed`) in SQLite via the `SMSLog` model, along with provider batch IDs and error messages.
- **Environment-Based Security:** Keeps API credentials out of source control using `.env`, `.env.example`, and `.gitignore`.

## Tech Stack

- **Backend:** Python 3.14.7, Django 6.1.4
- **SMS Provider:** TextBee.dev (REST API)
- **HTTP Client:** `requests`
- **Env Management:** `python-dotenv`
- **Database:** SQLite (`db.sqlite3`)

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
