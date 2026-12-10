# URL Shortener

A web-based URL shortening application built with Python, Flask, SQLite, HTML, CSS, and JavaScript.

## Overview

URL Shortener is a web application that allows users to transform long URLs into short, manageable links.

The application provides user authentication and a personal dashboard where users can create, manage, and track their shortened URLs.

Built with Flask and SQLite, the project explores practical web development concepts, including backend architecture, database management, authentication, and frontend interaction.

## Features

### User Authentication
- User registration with username and password validation.
- Secure password hashing.
- User login and logout.
- Session-based authentication.
- Protected routes for authenticated users.

### URL Management
- Convert long URLs into short links.
- Generate unique six-character short codes.
- Support for custom short codes.
- Validate submitted URLs.
- Store shortened URLs in an SQLite database.
- Delete previously created links.
- Associate each shortened URL with its owner.

### Link Tracking
- Track the number of clicks on each shortened URL.
- Support for link expiration dates.
- Automatically redirect visitors to the original destination.
- Display URL statistics through the user dashboard.

### User Interface
- Dedicated registration and login pages.
- Personal dashboard for managing shortened URLs.
- Frontend interactions using JavaScript.
- CSS-based styling and page layouts.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Backend web framework |
| SQLite | Database management |
| HTML5 | Frontend structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |
| Werkzeug | Password hashing and security utilities |
| Git & GitHub | Version control |

## Project Structure

```text
url-shortener/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── dashboard.html
│   │   ├── register.html
│   │   └── login.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       │
│       └── js/
│           └── script.js
│
├── tests/
│
├── run.py
├── requirements.txt
├── PROJECT_SPEC.md
├── README.md
├── urls.db
└── .gitignore
```

The `.venv` directory is used for the local Python virtual environment and is excluded from version control.

The repository includes an initialized SQLite database (`urls.db`) so that the database file is available when the project is cloned. If the database file is missing, the application can recreate it when initialized.

## Database Structure

The application uses SQLite with two main tables.

### Users

Stores registered user accounts.

| Column | Description |
|---|---|
| id | Unique user identifier |
| username | User's username |
| password_hash | Hashed user password |

### URLs

Stores shortened URLs and their associated information.

| Column | Description |
|---|---|
| id | Unique URL record identifier |
| short_code | Unique shortened URL code |
| long_url | Original destination URL |
| clicks | Number of recorded visits |
| expires_at | Link expiration date |
| user_id | ID of the user who created the link |

## Application Routes

| Route | Method | Description |
|---|---|---|
| `/` | GET | Main application page |
| `/register` | GET, POST | User registration |
| `/login` | GET, POST | User authentication |
| `/logout` | POST | User logout |
| `/dashboard` | GET | User dashboard |
| `/shorten` | POST | Create a shortened URL |
| `/delete/<short_code>` | POST | Delete a shortened URL |
| `/<short_code>` | GET | Redirect to the original URL |

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or later
- pip

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ArsD-Adm/url-shortener.git
   ```

2. Navigate to the project directory:

   ```bash
   cd url-shortener
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment.

   **Windows:**

   ```bash
   .venv\Scripts\activate
   ```

   **Linux / macOS:**

   ```bash
   source .venv/bin/activate
   ```

5. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the Flask development server:

```bash
python run.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000/
```

You can then register an account, log in, and access the application.

## How It Works

1. A user creates an account or logs into an existing account.
2. The authenticated user accesses their personal dashboard.
3. The user submits a long URL and optionally configures a custom short code and expiration date.
4. The application validates the submitted information.
5. A unique short code is generated when a custom code is not provided.
6. The URL information is stored in the SQLite database and associated with the user's account.
7. The shortened link can be shared with other users.
8. When someone visits the shortened link, the application retrieves the original URL, records the visit, and redirects the visitor to the destination.

## Development Status

The core application structure and major functionality have been implemented, including user authentication, URL shortening, database integration, link management, and redirection.

The project is currently under active development, with further improvements and additional features planned.

## License

No license has been specified yet.