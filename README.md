# Productivity App — Full Auth Flask Backend

A secure RESTful Flask API featuring session-based authentication, password hashing with `Flask-Bcrypt`, SQLite persistence with `Flask-Migrate`, user-scoped CRUD operations, and paginated resource listings.

## Installation & Setup

1. Install dependencies:
   ```bash
   pipenv install
   pipenv shell
   ```

2. Initialize and run database migrations:
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

3. Seed the database with sample users and notes.

4. Start the application:
   ```bash
   python app.py
   ```

## Features

- User registration and authentication.
- Secure password hashing using Flask-Bcrypt.
- Session-based authentication.
- User-specific resource access.
- Create, read, update, and delete operations.
- SQLite database persistence.
- Database migrations using Flask-Migrate.
- Paginated resource listings.
- Protected routes requiring authentication.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Bcrypt
- Flask-Migrate
- SQLite
- REST API

## Running the Application

Run:

```bash
python app.py
```

The API will run locally using the configured Flask development server.

## Database Management

To create new database migrations after modifying your models:

```bash
flask db migrate -m "Describe your changes"
flask db upgrade
```

## Version Control

To submit the project to GitHub:

```bash
git add .
git commit -m "Complete Full Auth Flask Backend Productivity App"
git push origin main
```

## Author

Developed as part of a Flask backend development project.
