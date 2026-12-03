# INKWELL – Blog Platform with Comments

## Project Overview
Inkwell is a full-stack blogging platform where users can register, sign in, publish stories, read community posts, and interact through comments. Authenticated authors can create, edit, and delete their own posts. Signed-in readers can comment and delete their own comments. Public visitors can browse, search, filter, and read posts without an account.

The application uses Python Flask for the backend, SQLAlchemy for database access, SQLite by default, and HTML, CSS, Bootstrap 5, and JavaScript for the frontend. JSON REST-style endpoints connect the frontend to the backend.

## Problem Statement
Writers need a simple online space to publish their ideas, while readers need a place to discover content and discuss it. Inkwell provides a centralized application for publishing, managing, discovering, and commenting on written content.

## Objectives
- Build a responsive blogging website.
- Implement registration, login, logout, and password hashing.
- Allow authenticated users to create blog posts.
- Allow authors to edit and delete only their own posts.
- Display author, category, date, excerpt, cover image, and article content.
- Provide text search and category filtering.
- Allow authenticated users to add comments.
- Allow comment authors to delete their own comments.
- Store users, posts, and comments in a relational database.
- Demonstrate REST APIs, ORM relationships, CRUD, and authorization.

## Technology Stack
**Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript, Google Fonts.  
**Backend:** Python, Flask, Flask-SQLAlchemy, Werkzeug Security, Flask Sessions.  
**Database:** SQLite by default; MySQL and PostgreSQL can be configured with SQLAlchemy drivers.

## Main Modules
### 1. Home Page and Blog Feed
Displays the latest published stories as cards containing the cover image, category, author, date, title, excerpt, and comment count. Data is loaded from the backend API.

### 2. User Registration
Users create an account with a unique username, email, and password. The backend validates input, prevents duplicate usernames/emails, hashes the password, and starts a session.

### 3. Login and Logout
Users can sign in using their username or email. Credentials are checked against the stored password hash. Logout clears the session.

### 4. Create Blog Post
A signed-in user can enter a title, short excerpt, category, optional cover image URL, and full article content. The post is linked to the authenticated author.

### 5. Read Blog Post
Visitors can open a post to read the complete article and view its author, category, dates, cover image, and comments.

### 6. Edit and Delete Posts
Only the original author can update or delete a post. Ownership is checked in the backend API. Deleting a post also removes its comments through the configured relationship cascade.

### 7. Comments
Signed-in users can comment on posts. Each comment shows its author and creation date. A user can delete only their own comments. Guests can read comments but must sign in to add one.

### 8. Search and Category Filter
Readers can search post titles, excerpts, and content, or filter by Life, Productivity, Creativity, Technology, and General.

## Application Workflow
**Reader:** Open home page → browse/search/filter → open article → read comments → sign in/register → add a comment.

**Author:** Register/sign in → select Write a story → enter article details → publish → read responses → edit/delete own story when needed.

## Database Design
### User
| Field | Description |
|---|---|
| id | Unique user identifier |
| username | Unique public username |
| email | Unique email address |
| password_hash | Hashed password |
| created_at | Account creation date |

### Post
| Field | Description |
|---|---|
| id | Unique post identifier |
| title | Article title |
| excerpt | Short introduction |
| content | Full article |
| category | Post category |
| cover_image | Optional image URL |
| created_at | Publication date |
| updated_at | Last update date |
| author_id | User who created the post |

### Comment
| Field | Description |
|---|---|
| id | Unique comment identifier |
| content | Comment message |
| created_at | Comment date |
| user_id | Comment author |
| post_id | Related blog post |

**Relationships:** One user can create many posts and comments. One post can have many comments. Every post belongs to one author, and every comment belongs to one user and one post. Deleting a post cascades to its comments.

## Folder Structure
```text
inkwell_blog_platform/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── write.html
│   └── post.html
└── static/
    ├── css/style.css
    └── js/
        ├── main.js
        ├── home.js
        ├── auth.js
        ├── write.js
        └── post.js
```

## Installation and Execution (Windows / VS Code)
1. Extract the ZIP and open the `inkwell_blog_platform` folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:
   ```powershell
   py -m venv venv
   ```
4. Activate it:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use Command Prompt: `venv\Scripts\activate.bat`.
5. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```
6. Start the application:
   ```powershell
   python app.py
   ```
7. Visit:
   ```text
   http://127.0.0.1:5000
   ```
The SQLite database and sample posts are initialized automatically on first launch. Keep the terminal running while using the site; press Ctrl+C to stop the server.

## Demo Writer Account
```text
Username: editor
Email:    editor@inkwell.demo
Password: Editor@123
```
Use the demo account to test the sample posts and their edit/delete controls. You can register another account to test creating your own posts and commenting. Change/remove demo credentials before deployment.

## REST API Reference
| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/api/me` | Public | Current session user |
| POST | `/api/register` | Public | Register account |
| POST | `/api/login` | Public | Sign in |
| POST | `/api/logout` | Session | Sign out |
| GET | `/api/posts` | Public | List/search/filter posts |
| GET | `/api/posts/<id>` | Public | Get post and comments |
| POST | `/api/posts` | Signed-in | Create post |
| PUT | `/api/posts/<id>` | Post owner | Edit post |
| DELETE | `/api/posts/<id>` | Post owner | Delete post |
| POST | `/api/posts/<id>/comments` | Signed-in | Add comment |
| DELETE | `/api/comments/<id>` | Comment owner | Delete comment |

### Example create-post request
```http
POST /api/posts
Content-Type: application/json
```
```json
{
  "title": "My First Blog Post",
  "excerpt": "A short introduction.",
  "category": "Life",
  "cover_image": "https://example.com/cover.jpg",
  "content": "This is the full article."
}
```

### Example comment request
```http
POST /api/posts/1/comments
Content-Type: application/json
```
```json
{"content": "Thanks for sharing this useful perspective!"}
```
Protected endpoints use the browser's Flask session cookie.

## Database Configuration
SQLite is the default and needs no database server. For PostgreSQL:
```powershell
pip install "psycopg[binary]"
$env:DATABASE_URL="postgresql+psycopg://username:password@localhost:5432/inkwell"
python app.py
```
For MySQL:
```powershell
pip install pymysql
$env:DATABASE_URL="mysql+pymysql://username:password@localhost:3306/inkwell"
python app.py
```
Create the target database in the database server first. Schema migrations are not included; use a migration tool before changing a deployed schema.

## Security Features
- Passwords are hashed using Werkzeug.
- Session-based login state.
- Post creation and commenting require authentication.
- Backend verifies post ownership before edit/delete.
- Backend verifies comment ownership before deletion.
- Input lengths and required fields are validated.
- SQLAlchemy ORM is used for database access.

For production, add CSRF protection, rate limiting, secure cookie settings, HTTPS, content sanitization, logging, and a production WSGI server. This is an educational starter project, not a hardened public publishing service.

## Manual Testing
| Test | Expected Result |
|---|---|
| Open home page | Seed stories appear |
| Register account | Account created and signed in |
| Duplicate username/email | Validation error |
| Valid login | Session created |
| Invalid login | Error displayed |
| Publish post | New story appears in feed |
| Open post | Full content and comments appear |
| Edit own post | Changes saved |
| Edit another user's post | Access denied |
| Delete own post | Post and comments removed |
| Search title/content | Matching posts appear |
| Filter category | Matching category posts appear |
| Add comment while signed in | Comment appears |
| Add comment as guest | Sign-in required |
| Delete own comment | Comment removed |
| Delete another user's comment | Access denied |

## Expected Outcome
Learners gain practical experience in frontend/backend integration, Flask routing, REST API development, relational database design, ORM relationships, authentication, ownership-based authorization, CRUD operations, search/filtering, and user-generated content workflows.

## Current Limitations
1. Article content is plain text; no rich-text editor.
2. Cover images are external URLs; image upload is not included.
3. No likes, bookmarks, tags, or follow system.
4. No email verification or password reset.
5. No pagination for large feeds.
6. No moderation dashboard or abuse reporting.
7. No automated test suite.
8. Default development server is not intended for production hosting.

## Future Enhancements
- Rich-text or Markdown editor with safe HTML sanitization.
- Image upload and cloud storage.
- Likes, bookmarks, tags, author profiles, and following.
- Pagination and advanced search.
- Email verification and password reset.
- Admin moderation and spam prevention.
- Draft and scheduled publishing.
- SEO metadata and social sharing.
- Comment notifications.
- Automated tests using pytest.
- Database migrations with Flask-Migrate.
- Production deployment with HTTPS, CSRF protection, rate limiting, and secure cookies.

## Conclusion
Inkwell demonstrates a complete basic content-publishing workflow using Flask, JavaScript, and a relational database. Users can register, publish and manage their own stories, discover content, and discuss articles through comments. The project is a practical foundation for academic demonstrations and can be extended into a richer publishing platform.

**Project:** INKWELL – Blog Platform with Comments  
**Type:** Full-Stack Web Application  
**Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript  
**Backend:** Python Flask  
**Database:** SQLite (default), MySQL/PostgreSQL configurable  
**ORM:** Flask-SQLAlchemy  
**Local URL:** `http://127.0.0.1:5000`
