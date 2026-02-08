# Saqqara Academy Web Application

This is a Django-based web application for the Saqqara Academy, featuring a multi-page website, user authentication, publication management, and a comment system. The project is primarily designed for educational purposes and showcases Django views, forms, authentication, and unit testing.

---

## Features

### Public Pages
- **Introduction Page** (`/`): The homepage introducing Saqqara Academy.
- **What is Saqqara** (`/whatisit/`): Explains the purpose and history of Saqqara.
- **Necropolis** (`/necropolis/`): Provides information about the Saqqara necropolis.
- **History** (`/history/`): Shows historical context.
- **Publications** (`/publications/`): Paginated list of publications.

### User Authentication
- **User Registration** (`/user/register/`): Allows new users to sign up.
- **Custom Login** (`/user/login/`): Users can log in with username and password.
- **Logout** (`/user/logout/`): Users can log out of the application.
- **Superuser/Admin Dashboard** (`/user/admin_dashboard/`): Accessible only by superusers to manage publications.

### Publication Management (Admin Only)
- **Create Publication** (`/user/publication/add/`)
- **Edit Publication** (`/user/publication/<id>/edit/`)
- **Delete Publication** (`/user/publication/<id>/delete/`)

### Comments
- **Comments Page** (`/comments/`): Logged-in users can submit and view comments.
