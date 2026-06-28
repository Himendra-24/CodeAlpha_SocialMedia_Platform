# 🌐 Linkora — Modern Social Networking Platform

<p align="center">
<b>A modern social media platform built with Django that enables users to connect, share ideas, and engage through posts and communities.</b>
<b>A production-ready social media platform built with Django that enables users to connect, share ideas, and engage through posts, threaded comments, and communities.</b>
</p>

---

## 🚀 Badges

![Django](https://img.shields.io/badge/BACKEND-DJANGO-darkgreen?style=for-the-badge&logo=django)
![Python](https://img.shields.io/badge/PYTHON-3.x-blue?style=for-the-badge&logo=python)
![SQLite](https://img.shields.io/badge/DATABASE-SQLite-blue?style=for-the-badge)
![HTML5](https://img.shields.io/badge/HTML-5-orange?style=for-the-badge&logo=html5)
![CSS3](https://img.shields.io/badge/CSS-3-blue?style=for-the-badge&logo=css3)
![JavaScript](https://img.shields.io/badge/JAVASCRIPT-ES6-yellow?style=for-the-badge&logo=javascript)
![Tailwind](https://img.shields.io/badge/TAILWIND-CSS-38bdf8?style=for-the-badge&logo=tailwindcss)
![Responsive](https://img.shields.io/badge/Responsive-Yes-success?style=for-the-badge)

---

## 💡 About The Project

Linkora is a production-ready, full-stack social networking platform where users can create profiles, share posts, interact with others through likes and threaded comments, and build meaningful online communities through the follow system.

The project emphasizes:
- 🎨 Modern, responsive UI design
- 🔐 Secure authentication and session management
- ⚡ Fast, scalable backend architecture with Django ORM
- 🔔 Real-time in-app notification system
- 📊 Admin statistics dashboard

---

## ✨ Key Features

### 👤 User Authentication & Security
- User registration and styled sign-in / sign-out
- Route protection with `LoginRequiredMixin`
- Session-based authentication
- CSRF token security on all form submissions
- Strict authorization (only authors can edit/delete their own posts)

### 🧑‍💼 User Profiles
- Custom profile pictures and cover images
- Developer bio, location, website URL, and comma-separated skills list
- Real-time counts of Followers, Following, and Posts
- Suggested users sidebar (shows users you don't follow yet)

### 📝 Posts & Collections
- Rich content posts with optional image uploads
- Inline post creation on the home feed
- Standalone Create and Edit post pages
- **Saved Posts** — bookmark posts to a personal collection
- Timestamps shown as relative elapsed time (e.g. "3 hours ago")

### ❤️ Likes
- Interactive one-click like/unlike system per post

### 💬 Threaded Comments & Replies
- Top-level comments on any post
- Nested reply support (parent → child comment structure)

### 👥 Follow System & Suggestions
- Follow / unfollow any user
- Followers and Following list pages for every user
- Dynamic sidebar suggesting developers to follow

### 🔍 Search
- Global search across:
  - **Users** (by username, first name, last name, bio, skills)
  - **Posts** (by content or author)

### 🔔 Notifications
- In-app notification center for: **Likes, Comments, Replies, and Follows**
- Unread notification badge counter in the navbar
- Auto-marks all notifications as read when the page is visited

### 📊 Admin Stats Dashboard
- Staff-only dashboard with:
  - Total Users, Posts, Likes, and Comments
  - Latest registered users
  - Top posters by post count

---

## 🧠 Tech Stack

| Layer      | Technology                                 |
|------------|--------------------------------------------|
| Backend    | Django (Python)                            |
| Database   | SQLite (via Django ORM)                    |
| Frontend   | HTML5, CSS3, JavaScript, Tailwind CSS (CDN)|
| Fonts      | Google Fonts (Geist / Inter)               |
| Icons      | Google Material Symbols                    |
| Images     | Pillow (for ImageField support)            |

---

## 🏗 Architecture

```
User Request
     ↓
Django URL Router (urls.py)
     ↓
Django Views (Class-Based Views + LoginRequiredMixin)
     ↓
Django ORM (Models)
     ↓
SQLite Database
     ↓
Template Engine (HTML + Context)
     ↓
Browser Response
```

---

## 📂 Project Structure

```
Codealpha_Task2/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
├── socialsphere_project/       # Project configuration
│   ├── settings.py
│   └── urls.py
├── apps/                       # Separated Django apps
│   ├── accounts/               # Registration, Login, Logout
│   ├── profiles/               # Profile, avatar, cover image, skills
│   ├── posts/                  # Posts, SavedPost (bookmarks)
│   ├── comments/               # Threaded comments & replies
│   ├── likes/                  # Like/unlike system
│   ├── followers/              # Follow relationships
│   └── core/                   # Home feed, Search, Notifications, Admin Stats
├── templates/                  # HTML templates
│   ├── base.html
│   ├── accounts/
│   ├── core/
│   ├── profiles/
│   └── posts/
├── static/                     # CSS, JS, static assets
└── media/                      # User-uploaded files
    ├── avatars/                # Profile pictures
    ├── covers/                 # Cover images
    └── posts/                  # Post images
```

---

## 📷 Screenshots

*(Add screenshots here)*

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Codealpha_Task2
```

### 2. Create and Activate a Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Requirements
```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Start the Development Server
```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** to view the application.

---

## 🔑 Default Admin Credentials

| Field    | Value       |
|----------|-------------|
| Username | `admin`     |
| Password | `adminpass` |

---

## 🔒 Security

- ✅ CSRF Protection on all forms
- ✅ Password hashing (Django's built-in validators)
- ✅ Session-based authentication
- ✅ `LoginRequiredMixin` on all protected routes
- ✅ Object-level authorization (only owners can edit/delete)
- ✅ Staff-only access to the Admin Stats Dashboard

---

## 🧪 Testing

```bash
python manage.py test
```

✔ User Registration  
✔ User Login & Logout  
✔ Post Creation  
✔ Liking Posts  
✔ Commenting  
✔ Follow System  
✔ Notification Generation  

Expected output:
```
System check identified no issues (0 silenced).
Ran 3 tests in ~3.8s

OK
```

---

## 🎯 Future Enhancements

- 💬 Real-Time Chat (WebSockets)
- 📖 Stories Feature
- 🎥 Video Upload Support
- 👥 Groups & Communities
- 🤖 AI Content Moderation

---

## 🙌 Acknowledgement

Built as a professional internship project (CodeAlpha) using Django, implementing real-world social networking concepts, scalable MVC architecture, and a responsive premium user experience.

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
