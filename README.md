
# OFF THE GRID. — Blog Platform

A multi-user blogging platform built with **Django**, developed as part of the Django 2BA2 course at **ESPRIT School of Business**.

OFF THE GRID is a collaborative blogging space where users can create and manage publications, interact with other authors, build their own profiles, and explore content through a personalized feed.

The project combines Django backend development, database management, user authentication, and a custom-designed responsive interface.

---

## Overview

The platform provides an interactive environment for content creation and community engagement.

Users can:
- Create an account and authenticate securely.
- Customize their personal profiles.
- Publish, edit, and delete blog posts.
- Upload images with their publications.
- Like posts and interact through comments.
- Follow other authors.
- Explore a personalized feed.
- Search for users and publications.

---

## Features

### Authentication & User Management
- User registration and login.
- Logout functionality.
- Profile creation through Django signals.
- Profile editing, including avatar and biography.
- User discovery and search.

### Blog Management
- Create, edit, and delete publications.
- Upload images.
- View individual post details.
- Automatic publication timestamps.
- Author-based content management.

### Social Interaction
- Like and unlike publications.
- Add comments to posts.
- Delete your own comments.
- Follow and unfollow other users.
- Personalized feed based on followed authors.

### Search & Navigation
- Search for users.
- Search for publications.
- Pagination for search results.
- Dedicated user profile pages.

### User Interface
- Custom OFF THE GRID visual identity.
- Neo-Brutalist / Art School inspired design.
- Responsive layouts.
- Custom CSS styling.
- Consistent navigation and page layouts.

---

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.13.7 | Backend programming |
| Django 5.2.20 | Web framework |
| SQLite | Relational database |
| HTML5 | Page structure |
| CSS3 | Custom styling |
| Bootstrap 5 | Responsive layout components |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |

---

## Project Structure

```text
blog-platform/
│
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── signals.py
│   ├── urls.py
│   └── views.py
│
├── blog/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── accounts/
│   ├── blog/
│   └── base.html
│
├── media/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Database Models

The application uses Django ORM to manage its data.

### Profile
Extends the default Django User model through a One-to-One relationship.

Main attributes:
- User relationship
- Biography
- Avatar
- Following relationships

### Post
Represents a publication created by a user.

Main attributes:
- Author
- Title
- Content
- Image
- Likes
- Creation and update timestamps

### Comment
Represents a comment associated with a publication.

Main attributes:
- Post relationship
- Author
- Content
- Creation timestamp

---

## Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/hagerkhlas-max/blog-platform.git
cd blog-platform
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account (optional)

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

---

## Django Administration

The Django administration interface is available at:

http://127.0.0.1:8000/admin/

Use your superuser credentials to access the administration panel.

---

## Development & Validation

To verify the Django project configuration, run:

```bash
python manage.py check
```

The project has been validated using Django's system checks.

---

## Notes

- SQLite is used for local development.
- The database is initialized through Django migrations.
- User-uploaded media files are stored locally.
- The project is currently configured for development and educational purposes.
- Production deployment requires additional configuration, including security settings, a production database, and appropriate static and media file hosting.

---

## Author

**Hager Khlas**

Business Analytics Master's Student  
ESPRIT School of Business

GitHub: [@hagerkhlas-max](https://github.com/hagerkhlas-max)

---

*OFF THE GRID. — IDEAS WITHOUT PERMISSION.*
