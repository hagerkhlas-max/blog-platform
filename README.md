# OFF THE GRID.
### IDEAS WITHOUT PERMISSION.

<p align="center">
  <strong>A SOCIAL PUBLISHING PLATFORM</strong><br>
  Create. Publish. Connect. Discover.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13.7-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.13.7">
  <img src="https://img.shields.io/badge/Django-5.2.20-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django 5.2.20">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Frontend-Bootstrap%205.3.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Bootstrap">
  <img src="https://img.shields.io/badge/Status-Developed-B7FF55?style=for-the-badge" alt="Project status">
</p>

---

## TABLE OF CONTENTS

| Section | Description |
|---|---|
| [01. Executive Summary](#01--executive-summary) | Project overview and concept |
| [02. Project Scope](#02--project-scope) | Objectives and functional scope |
| [03. Application Showcase](#03--application-showcase) | Screenshots and user interface |
| [04. Functional Specifications](#04--functional-specifications) | Features, operations and access rules |
| [05. User Experience & Design](#05--user-experience--design) | Interface principles and visual identity |
| [06. Technology Stack](#06--technology-stack) | Technologies and dependencies |
| [07. Technical Architecture](#07--technical-architecture) | Application structure and responsibilities |
| [08. Database Design](#08--database-design) | Models, attributes and relationships |
| [09. Application Workflows](#09--application-workflows) | Core backend processing |
| [10. Security & Access Control](#10--security--access-control) | Authentication and permission mechanisms |
| [11. Installation & Execution](#11--installation--execution) | Local setup instructions |
| [12. Testing & Validation](#12--testing--validation) | Verification approach and results |
| [13. Project Status & Limitations](#13--project-status--limitations) | Current implementation and future work |
| [14. Project Team](#14--project-team) | Authors and academic context |

---

# 01 — EXECUTIVE SUMMARY

## 1.1 Project Overview

**OFF THE GRID** is a multi-user social blogging platform developed with **Python and Django** as part of the Django 2BA2 course at **ESPRIT School of Business**.

The application provides a digital publishing environment in which users can create and manage publications, customize personal profiles, interact with content and establish connections with other members.

Rather than implementing a conventional single-author blog, the project introduces a multi-user architecture built around individual accounts, user-generated publications and social interactions.

The platform combines Django's backend capabilities with a custom-designed frontend inspired by Neo-Brutalism and contemporary Art School aesthetics.

## 1.2 The Concept

The application is structured around four principles:

| Principle | Description |
|---|---|
| **CREATE** | Publish original content with titles, text and optional images. |
| **CONNECT** | Follow other members and interact with their publications. |
| **DISCOVER** | Explore publications and find members through search. |
| **EXPRESS** | Build a personal profile and share individual perspectives. |

## 1.3 Project Information

| Attribute | Details |
|---|---|
| Project name | OFF THE GRID |
| Application type | Multi-user social blogging platform |
| Framework | Django 5.2.20 |
| Programming language | Python 3.13.7 |
| Database | SQLite |
| Academic context | Django 2BA2 |
| Institution | ESPRIT School of Business |
| Development environment | Local development |
| Repository | [github.com/hagerkhlas-max/blog-platform](https://github.com/hagerkhlas-max/blog-platform) |

---

# 02 — PROJECT SCOPE

## 2.1 Objectives

The project aims to apply fundamental backend and full-stack web development concepts through the design and implementation of a functional Django application.

The main objectives are:

- Structure a Django project using dedicated applications.
- Implement account creation and authentication.
- Design relational data models using Django ORM.
- Develop publication management through CRUD operations.
- Implement user profiles and image uploads.
- Create social relationships between members.
- Enable interactions through likes and comments.
- Provide search and content discovery mechanisms.
- Develop a consistent interface using Django templates, Bootstrap and custom CSS.
- Apply authentication and ownership checks to protected operations.

## 2.2 Functional Scope

The application covers the following functional domains:

| Functional domain | Included capabilities |
|---|---|
| Account management | Registration, login and logout |
| Profile management | Profile consultation, biography and avatar editing |
| Content management | Publication creation, consultation, modification and deletion |
| Social interactions | Likes, comments and follow/unfollow |
| Content discovery | User search and publication search |
| Personalized content | Feed based on followed members |
| Navigation | Shared navigation and authentication-dependent links |
| Administration | Django administration interface |

---

# 03 — APPLICATION SHOWCASE

The following screenshots illustrate the application's main interfaces and user journeys.

## 3.1 Homepage & Public Publications

The homepage introduces the platform's identity and provides access to the publication environment.

### Homepage

![OFF THE GRID homepage](screenshots/homepage.png)

*Landing interface featuring the application's branding and navigation.*

### Publications Overview

![Publications overview](screenshots/homepage-posts.png)

*Publication cards displayed in the main community feed.*

## 3.2 Account Management

The account module provides registration and authentication interfaces.

### Registration

![Registration page](screenshots/register.png)

*Account creation interface using Django's user creation form.*

### Login

![Login page](screenshots/login.png)

*Authentication interface for existing members.*

## 3.3 User Profiles

Each member has a profile associated with their Django user account.

### Profile Overview

![Profile overview](screenshots/profile-top.png)

*Profile information, avatar and social information.*

### Profile Publications

![Profile publications](screenshots/profile-posts.png)

*Publications associated with the selected member.*

### Profile Editing — Access

![Profile editing access](screenshots/edit-profile-top.png)

*Profile editing entry point and introductory information.*

### Profile Editing — Form

![Profile editing form](screenshots/edit-profile-bottom.png)

*Form fields for updating biography and avatar.*

## 3.4 Publication Management

Authenticated members can create, edit and delete their own publications.

### Publication Creation — Form Introduction

![Create publication top](screenshots/create-post-top.png)

*Publication title and initial form fields.*

### Publication Creation — Content and Image

![Create publication bottom](screenshots/create-post-bottom.png)

*Content entry, image upload and publication action.*

### Publication Details

![Publication details top](screenshots/post-detail-top.png)

*Individual publication view with its main content and contextual information.*

![Publication details content](screenshots/post-detail-content.png)

*Publication text and associated comments section.*

## 3.5 Social Interaction & Discovery

### Personalized Feed

![Personalized feed](screenshots/my-feed.png)

*Publications created by members followed by the authenticated user.*

### User Search

![User search](screenshots/user-search.png)

*Search interface for discovering members by username.*

### Publication Search

![Publication search](screenshots/post-search.png)

*Search results based on publication titles and content.*

---

# 04 — FUNCTIONAL SPECIFICATIONS

This section describes the main application capabilities and their implementation scope.

## 4.1 Account Management

| Operation | Description | Access |
|---|---|---|
| Registration | Create an account with a username and password. | Public |
| Login | Authenticate using account credentials. | Public |
| Logout | End the authenticated session. | Authenticated |
| Profile consultation | View a member's profile. | Public |
| Profile editing | Update biography and avatar. | Authenticated; own profile |

Registration uses a customized Django `UserCreationForm`. Upon successful registration, the user is automatically authenticated and redirected to the main publication page.

## 4.2 Profile Management

| Feature | Implementation |
|---|---|
| Profile association | One-to-one relationship with Django User |
| Biography | Optional text field |
| Avatar | Optional image field |
| Publications | Retrieved through the user's related posts |
| Following | Many-to-many relationship between profiles |
| Profile editing | Django ModelForm |

Profiles are created automatically through Django model signals when a new user account is saved.

## 4.3 Publication Management

Publication management follows the standard CRUD pattern.

| Operation | Description | Access rule |
|---|---|---|
| Create | Create a publication with title, content and optional image. | Authenticated users |
| Read | Browse the publication list and individual details. | Public |
| Update | Modify an existing publication. | Publication author |
| Delete | Delete an existing publication. | Publication author |

Each publication is associated with its author through a foreign-key relationship.

## 4.4 Social Interactions

| Feature | Description | Access rule |
|---|---|---|
| Like | Add the authenticated user to a publication's likes. | Authenticated |
| Unlike | Remove the user's existing like. | Authenticated |
| Comment | Submit a comment on a publication. | Authenticated |
| Delete comment | Remove a comment. | Comment author |
| Follow | Establish a directional relationship with another profile. | Authenticated |
| Unfollow | Remove an existing following relationship. | Authenticated |

The follow mechanism includes a check preventing users from following their own profile.

## 4.5 Search & Content Discovery

| Search feature | Search criteria | Implementation |
|---|---|---|
| User search | Username | `username__icontains` |
| Publication search | Title or content | Django `Q` objects |
| Personalized feed | Authors followed by the current user | ORM relationship filtering |

Search results are ordered alphabetically for users and chronologically for publications.

## 4.6 Pagination

The public publication list, personalized feed and publication search use Django's `Paginator`.

| Parameter | Configuration |
|---|---|
| Publications per page | 6 |
| Ordering | Most recent first |
| Navigation | Page-based pagination |

---

# 05 — USER EXPERIENCE & DESIGN

## 5.1 Design Direction

The visual identity of OFF THE GRID follows a combination of **Neo-Brutalism and Art School aesthetics**.

The interface emphasizes contrast, geometric structure and typography rather than conventional minimalist styling.

Its visual principles include:

- Strong black borders.
- Hard offset shadows.
- High-contrast accent colors.
- Monospaced typography.
- Rectangular cards and buttons.
- Consistent navigation and content hierarchy.

## 5.2 Visual Design System

The following values are defined in the custom CSS stylesheet.

| Design element | Value | Purpose |
|---|---|---|
| Main background | `#F4F1E9` | Warm neutral background |
| Card background | `#FFFFFF` | Content surfaces |
| Main text | `#111111` | Primary contrast |
| Accent blue | `#3155FF` | Links and primary actions |
| Accent red | `#F05A42` | Secondary visual accent |
| Accent green | `#B7FF55` | Highlight and interactive states |
| Border | `2px solid #111111` | Strong component definition |
| Hard shadow | `5px 5px 0 #111111` | Neo-Brutalist depth |

## 5.3 Typography

| Font | Usage |
|---|---|
| IBM Plex Mono | Main interface typography |
| Space Mono | Headings and selected interface elements |

Both typefaces are loaded through Google Fonts.

## 5.4 Frontend Structure

The frontend combines:

- Django Template Language for dynamic page rendering.
- Bootstrap 5.3.3 for layout and interface components.
- Custom CSS for the application's visual identity.
- Bootstrap's JavaScript bundle for interactive Bootstrap components.

A shared `base.html` template provides the common navigation, page structure and Django message display.

Navigation elements adapt to the authentication state of the current user.

---

# 06 — TECHNOLOGY STACK

## 6.1 Technical Overview

| Layer | Technology | Role |
|---|---|---|
| Programming language | Python 3.13.7 | Backend development |
| Web framework | Django 5.2.20 | Application architecture and request handling |
| Database | SQLite | Relational data persistence |
| Data access | Django ORM | Database queries and relationships |
| Template engine | Django Template Language | Dynamic HTML rendering |
| Markup | HTML5 | Page structure |
| Styling | CSS3 | Custom visual presentation |
| CSS framework | Bootstrap 5.3.3 | Layout and interface components |
| Typography | IBM Plex Mono, Space Mono | Visual identity |
| Image dependency | Pillow 13.0.0 | Image support |
| Version control | Git | Source code versioning |
| Repository hosting | GitHub | Remote source code repository |

## 6.2 Python Dependencies

The project dependencies are declared in `requirements.txt`.

| Package | Version | Purpose |
|---|---:|---|
| Django | 5.2.20 | Web application framework |
| Pillow | 13.0.0 | Image handling support |
| asgiref | 3.14.0 | ASGI-related compatibility dependency |
| sqlparse | 0.6.1 | SQL parsing dependency |

The dependencies can be installed with:

```bash
pip install -r requirements.txt
```

---

# 07 — TECHNICAL ARCHITECTURE

## 7.1 Architectural Organization

The project follows Django's application-based architecture.

It separates account-related functionality from publication-related functionality, while shared templates and project-level configuration remain centralized.

```text
blog-platform/
│
├── accounts/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── signals.py
│   ├── apps.py
│   ├── urls.py
│   └── tests.py
│
├── blog/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── tests.py
│
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
│   ├── accounts/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile_detail.html
│   │   ├── profile_form.html
│   │   └── user_search.html
│   │
│   ├── blog/
│   │   ├── feed.html
│   │   ├── post_confirm_delete.html
│   │   ├── post_form.html
│   │   ├── post_list.html
│   │   ├── post_detail.html
│   │   └── post_search.html
│   │
│   └── base.html
│
├── static/
│   └── css/
│       └── style.css
│
├── media/
├── screenshots/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The tree presents the main application structure; generated migration files and local runtime contents are not expanded.*

## 7.2 Application Responsibilities

| Component | Responsibility |
|---|---|
| `accounts` | User registration, authentication, profile management and following relationships |
| `blog` | Publications, comments, likes, feed and content search |
| `blog_project` | Django settings and project-level URL configuration |
| `templates/accounts` | Account and profile interfaces |
| `templates/blog` | Publication and feed interfaces |
| `templates/base.html` | Shared layout and navigation |
| `static/css` | Custom stylesheets |
| `media` | User-uploaded images during local development |
| `screenshots` | Documentation images |

## 7.3 Request Processing

A typical request follows Django's standard request-response lifecycle:

1. The browser sends an HTTP request.
2. Django's URL configuration resolves the requested route.
3. The corresponding view processes the request.
4. The view interacts with models through Django ORM when necessary.
5. Data is passed to the appropriate template.
6. Django renders the HTML response and returns it to the browser.

---

# 08 — DATABASE DESIGN

## 8.1 Database Overview

The application uses SQLite and Django ORM to manage its relational data.

The main application entities are:

- `User` — Django's built-in authentication model.
- `Profile` — Additional information associated with each user.
- `Post` — User-generated publications.
- `Comment` — Comments associated with publications.

The project relies on Django's built-in `User` model rather than defining a separate custom authentication model.

## 8.2 Entity Specifications

### User

The standard Django authentication model is used for account identity and authentication.

The application relies on its username and authentication mechanisms and uses it as the reference entity for profiles, publications, comments and likes.

### Profile

| Field | Type | Constraints / Purpose |
|---|---|---|
| `user` | OneToOneField → User | One associated profile per user |
| `bio` | TextField | Optional biography |
| `avatar` | ImageField | Optional image stored under `avatars/` |
| `following` | ManyToManyField → Profile | Directional following relationships |

### Post

| Field | Type | Constraints / Purpose |
|---|---|---|
| `author` | ForeignKey → User | Publication owner |
| `title` | CharField | Maximum length: 200 characters |
| `content` | TextField | Publication content |
| `image` | ImageField | Optional image stored under `posts/` |
| `likes` | ManyToManyField → User | Users who liked the publication |
| `created_at` | DateTimeField | Automatically populated at creation |
| `updated_at` | DateTimeField | Automatically updated on modification |

### Comment

| Field | Type | Constraints / Purpose |
|---|---|---|
| `post` | ForeignKey → Post | Associated publication |
| `author` | ForeignKey → User | Comment author |
| `content` | TextField | Comment content |
| `created_at` | DateTimeField | Automatically populated at creation |

## 8.3 Entity Relationships

| Relationship | Cardinality | Description |
|---|---|---|
| User → Profile | One-to-One | Each user has one associated profile |
| User → Post | One-to-Many | A user can create multiple publications |
| Post → Comment | One-to-Many | A publication can contain multiple comments |
| User → Comment | One-to-Many | A user can write multiple comments |
| Profile → Profile | Many-to-Many | Profiles can follow other profiles |
| Post → User (likes) | Many-to-Many | Users can like multiple publications |

## 8.4 Relationship Characteristics

Several model design choices are particularly relevant:

**One-to-One Profile Association**

The `Profile` model uses a `OneToOneField` with Django's `User` model. This establishes a dedicated profile for each account.

**Directional Following Relationship**

The `following` field uses a self-referential `ManyToManyField` with `symmetrical=False`.

This allows one profile to follow another without automatically establishing the reverse relationship.

**Publication Likes**

The `likes` field represents a many-to-many association between users and publications. A user can like multiple posts, and a post can receive likes from multiple users.

**Cascade Deletion**

The `on_delete=models.CASCADE` configuration is used on the profile, publication and comment foreign-key relationships. Deleting a referenced record also deletes dependent records.

---

# 09 — APPLICATION WORKFLOWS

## 9.1 Automatic Profile Creation

The accounts application uses Django's `post_save` signal.

When a new `User` instance is created, the `create_user_profile` receiver creates the corresponding `Profile`.

A second receiver saves the associated profile when the user instance is saved.

This avoids requiring a separate profile creation operation during normal registration.

## 9.2 Publication Creation

Publication creation follows this sequence:

1. An authenticated user opens the publication form.
2. The submitted data is processed through `PostForm`.
3. The form is validated.
4. The view calls `save(commit=False)`.
5. The current authenticated user is assigned as the publication author.
6. The publication is saved to the database.
7. The user is redirected to the publication list.

Assigning the author in the view ensures that the submitted form does not determine the publication owner.

## 9.3 Personalized Feed

The personalized feed retrieves the profiles followed by the authenticated user.

The application then:

1. Retrieves the user IDs associated with those profiles.
2. Filters publications according to their authors.
3. Orders the resulting publications by creation date.
4. Paginates the results.

This creates a feed based on the user's following relationships.

## 9.4 Search Processing

Publication search uses Django's `Q` objects to combine two conditions:

- The title contains the search term.
- The content contains the search term.

The conditions are combined using an OR operation.

User search uses a case-insensitive username lookup through `icontains`.

## 9.5 Publication and Comment Ownership

Before modifying or deleting a publication, the view compares its author with the authenticated user.

The comment deletion view performs an equivalent ownership check.

These checks enforce the application's ownership rules at the view level.

---

# 10 — SECURITY & ACCESS CONTROL

## 10.1 Authentication

The application relies on Django's built-in authentication framework.

The implementation uses:

- `UserCreationForm` through a customized registration form.
- `AuthenticationForm` for login.
- Django's `login()` and `logout()` functions.
- Session middleware.
- `login_required` decorators for protected views.

## 10.2 Access Control Matrix

| Operation | Anonymous visitor | Authenticated user | Resource owner |
|---|---:|---:|---:|
| Browse public publications | Yes | Yes | Yes |
| View publication details | Yes | Yes | Yes |
| Search publications | Yes | Yes | Yes |
| Search users | Yes | Yes | Yes |
| View profiles | Yes | Yes | Yes |
| Create publication | No | Yes | Yes |
| Edit publication | No | No, unless owner | Yes |
| Delete publication | No | No, unless owner | Yes |
| Like / unlike | No | Yes | Yes |
| Add comment | No | Yes | Yes |
| Delete comment | No | No, unless author | Yes |
| Follow / unfollow | No | Yes | Yes |
| Edit profile | No | Own profile only | Yes |

## 10.3 Framework-Level Protections

The Django configuration includes:

| Mechanism | Configuration |
|---|---|
| Authentication middleware | Enabled |
| Session middleware | Enabled |
| CSRF middleware | Enabled |
| Security middleware | Enabled |
| Clickjacking protection | `XFrameOptionsMiddleware` enabled |
| Password validation | Django password validators configured |
| Ownership checks | Applied in protected publication and comment views |

These mechanisms provide a development-level foundation for authentication and access control. They should not be interpreted as a substitute for a complete production security review.

## 10.4 Development Configuration Notice

The current settings are configured for local development.

Before production deployment, the application requires additional configuration, including:

- Moving `SECRET_KEY` into an environment variable.
- Replacing any previously exposed secret key.
- Setting `DEBUG = False`.
- Configuring `ALLOWED_HOSTS`.
- Reviewing production database settings.
- Configuring static and media file serving.
- Reviewing deployment-specific security settings.

---

# 11 — INSTALLATION & EXECUTION

## 11.1 Prerequisites

| Requirement | Version / Details |
|---|---|
| Python | 3.13.7 used during development |
| Git | Required to clone the repository |
| pip | Python package installer |
| Code editor | Any compatible editor |
| Browser | Any modern web browser |

## 11.2 Clone the Repository

```bash
git clone https://github.com/hagerkhlas-max/blog-platform.git
cd blog-platform
```

## 11.3 Create a Virtual Environment

```bash
python -m venv .venv
```

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

## 11.4 Install Dependencies

```bash
pip install -r requirements.txt
```

## 11.5 Apply Database Migrations

```bash
python manage.py migrate
```

This initializes the local SQLite database using the project's migrations.

## 11.6 Create an Administrator Account (Optional)

```bash
python manage.py createsuperuser
```

Follow the terminal instructions to create an administrator account.

## 11.7 Run the Development Server

```bash
python manage.py runserver
```

The application will be available at:

**Application:** http://127.0.0.1:8000/

**Django Administration:** http://127.0.0.1:8000/admin/

The Django administration interface is available to authorized administrator accounts.

---

# 12 — TESTING & VALIDATION

## 12.1 Validation Approach

The main application workflows have been exercised manually in the local development environment.

The validation process covered the following functional areas:

| Test area | Operations exercised |
|---|---|
| Authentication | Registration, login and logout |
| Profiles | Profile consultation and editing |
| Images | Avatar and publication image uploads |
| Publications | Creation, modification and deletion |
| Likes | Like and unlike operations |
| Comments | Comment creation and deletion |
| Social relationships | Follow and unfollow |
| Personalized content | Feed based on followed users |
| User discovery | Username search |
| Content discovery | Publication search |
| Navigation | Access to public and authenticated interfaces |

## 12.2 Django System Check

The following command was executed:

```bash
python manage.py check
```

Observed result:

```text
System check identified no issues (0 silenced).
```

This confirms that Django's system checks did not report configuration issues at the time of execution.

## 12.3 Automated Testing Status

The current `accounts/tests.py` and `blog/tests.py` files contain Django's initial test module structure but no implemented automated test cases.

Therefore, the validation described above refers to manual functional checks and Django system checks, not an automated test suite or measured test coverage.

Automated tests remain a potential improvement.

---

# 13 — PROJECT STATUS & LIMITATIONS

## 13.1 Current Implementation

| Area | Status |
|---|---|
| Django project structure | Implemented |
| User registration and authentication | Implemented |
| Profile management | Implemented |
| Automatic profile creation | Implemented |
| Publication CRUD | Implemented |
| Image upload support | Implemented |
| Likes and comments | Implemented |
| Follow / unfollow | Implemented |
| Personalized feed | Implemented |
| User and publication search | Implemented |
| Pagination | Implemented |
| Custom visual identity | Implemented |
| Local execution | Available |
| Automated test suite | Not implemented |
| Production deployment | Not implemented |

## 13.2 Current Limitations

The current version is a locally developed application.

Its main limitations include:

- SQLite is used as the development database.
- Automated test cases have not yet been implemented.
- Production deployment has not been configured.
- Production security settings still require configuration.
- Advanced notification and moderation mechanisms are outside the current scope.

## 13.3 Potential Future Improvements

Possible extensions include:

| Area | Potential improvement |
|---|---|
| Testing | Automated unit and integration tests |
| Deployment | Production hosting and domain configuration |
| Database | Migration to PostgreSQL for a production environment |
| Security | Environment-based configuration and deployment hardening |
| User engagement | Notifications for likes, comments and new followers |
| Content discovery | Advanced filters and sorting |
| Administration | Additional moderation workflows |
| Analytics | Publication and engagement statistics |

These are potential extensions and are not part of the current implementation.

---

# 14 — PROJECT TEAM

## Authors

**Hager Khlas**  
**Ahmed Ben Arfa**

**Academic program:** Business Analytics  
**Institution:** ESPRIT School of Business  
**Course:** Django 2BA2

### Source Code

[GitHub Repository — OFF THE GRID](https://github.com/hagerkhlas-max/blog-platform)

---

<p align="center">
  <strong>OFF THE GRID.</strong><br>
  <strong>IDEAS WITHOUT PERMISSION.</strong><br><br>
  <em>Built to create. Designed to connect. Made to express.</em>
</p>