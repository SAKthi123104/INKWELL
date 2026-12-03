# INKWELL

# INKWELL – Blog Platform with Comments

## 1. Project Overview

INKWELL is a web-based Blog Platform with Comments developed using Python Flask, HTML, CSS, JavaScript, and SQLite.

The main purpose of this project is to allow users to create, publish, read, and manage blog posts. Registered users can also interact with blog posts by adding comments.

The platform provides a simple, user-friendly interface where writers can share their thoughts, ideas, knowledge, and experiences with other users.

## 2. Project Objectives

- To develop an interactive online blogging platform.
- To allow users to register and log in securely.
- To enable users to create, edit, and delete their own blog posts.
- To allow readers to view and search blog posts.
- To provide a comment section for user interaction.
- To organize blog posts using categories.
- To provide a responsive and user-friendly interface.

## 3. Technologies Used

### Frontend
- HTML5 – Structure of web pages.
- CSS3 – Styling and layout.
- JavaScript – Client-side interactions.
- Bootstrap 5 – Responsive design.
- Google Fonts – Typography.

### Backend
- Python – Main programming language.
- Flask – Web application framework.
- Flask-SQLAlchemy – Database integration.

### Database
- SQLite – Stores user information, blog posts, and comments.
- SQLAlchemy ORM – Handles database operations.

## 4. Main Features

### User Registration
- New users can create an account.
- Users provide a username, email, and password.
- Passwords are securely hashed before storage.

### User Login and Logout
- Registered users can log in using their credentials.
- Session-based authentication is used.
- Users can securely log out.

### Create Blog Posts
- Logged-in users can write new blog posts.
- Users can provide a title, content, category, and cover image URL.

### View Blog Posts
- All published posts are displayed on the home page.
- Users can open individual posts to read the complete content.

### Edit and Delete Posts
- Authors can edit their own blog posts.
- Authors can delete their own posts.
- Unauthorized users cannot modify another author's posts.

### Comment System
- Logged-in users can add comments to blog posts.
- Comments are displayed below the related post.
- Users can delete their own comments.

### Search and Category Filter
- Users can search for blog posts.
- Posts can be filtered based on categories.

### Responsive Design
- The website supports desktop, tablet, and mobile screens.
- Bootstrap and custom CSS are used for responsive layouts.

## 5. Project Folder Structure

```text
INKWELL_Blog_Platform/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── write.html
│   └── post.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        ├── main.js
        ├── home.js
        ├── auth.js
        ├── write.js
        └── post.js
```

## 6. Installation and Setup

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify Python installation:

```bash
python --version
```

### Step 2: Extract the Project

Extract the downloaded ZIP file into your desired folder.

Open the extracted project folder in Visual Studio Code.

### Step 3: Create a Virtual Environment

Open the VS Code terminal and execute:

```bash
py -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open the Website

Open your browser and visit:

http://127.0.0.1:5000

The INKWELL Blog Platform is now running locally.

## 7. Database Structure

The application uses SQLite as its default database.

The main database entities are:

### User
Stores registered user details.

- User ID
- Username
- Email
- Password Hash

### Post
Stores blog post information.

- Post ID
- Title
- Content
- Category
- Cover Image URL
- Author ID
- Created Date
- Updated Date

### Comment
Stores comments added by users.

- Comment ID
- Comment Content
- User ID
- Post ID
- Created Date

### Database Relationships

- One user can create multiple blog posts.
- One blog post can have multiple comments.
- One user can write multiple comments.
- Each blog post belongs to one author.
- Each comment belongs to one user and one blog post.

## 8. Application Workflow

1. A new user visits the website.
2. The user creates an account using the registration page.
3. The registered user logs in.
4. The user can create and publish a blog post.
5. Other users can view the published blog posts.
6. Logged-in users can add comments.
7. Authors can edit or delete their own posts.
8. Users can delete their own comments.
9. Users can search and filter blog posts.
10. Users can log out of the application.

## 9. Security Features

- Password hashing is implemented.
- Session-based user authentication is provided.
- Users can modify only their own blog posts.
- Users can delete only their own comments.
- Server-side validation is used for important operations.
- Database operations are handled using SQLAlchemy ORM.

## 10. Demo Login Credentials

The application includes a sample demo writer account.

**Username:** editor

**Email:** editor@inkwell.demo

**Password:** Editor@123

You can use these credentials to test the application.

## 11. Future Enhancements

The project can be improved by adding:

- User profile management.
- Profile picture uploads.
- Blog image uploads.
- Rich text editor.
- Like and share functionality.
- Email verification.
- Password reset functionality.
- Admin dashboard.
- Notification system.
- Pagination for blog posts.
- Deployment to cloud hosting platforms.

## 12. Advantages

- Easy to use and understand.
- Simple and responsive user interface.
- Secure user authentication.
- Allows users to share knowledge and ideas.
- Supports interaction through comments.
- Provides search and category filtering.
- Easy to maintain and extend.

## 13. Conclusion

INKWELL – Blog Platform with Comments is a web-based application that provides an effective platform for creating, publishing, and sharing blog posts.

It allows users to register, log in, write articles, manage their own posts, and interact with other users through comments.

The project demonstrates the practical implementation of frontend development, backend programming, database connectivity, authentication, and CRUD operations using Python Flask.

This project can be further enhanced with additional features such as user profiles, notifications, image uploads, and cloud deployment.

---

**Project Name:** INKWELL – Blog Platform with Comments

**Frontend:** HTML, CSS, JavaScript, Bootstrap 5

**Backend:** Python Flask

**Database:** SQLite

**IDE:** Visual Studio Code
