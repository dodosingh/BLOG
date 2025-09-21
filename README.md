# 📝 Blog Project - Full-Stack Flask Blog Application

A modern, feature-rich blog web application built with Flask and SQLAlchemy ORM. This project includes user authentication, rich text editing, social features, and a professional UI design.

## ✨ Features

### 🔐 User Authentication & Profiles
- **User Registration & Login** with secure password hashing
- **Instagram-like Profile System** with profile pictures and bios
- **Follow/Unfollow System** with follower/following counts
- **Profile Statistics** showing posts, followers, and following counts
- **Interactive Dropdowns** for viewing followers and following lists

### 📝 Blog Management
- **Rich Text Editor** (Quill.js) for creating and editing posts
- **Image Upload** support within posts and profile pictures
- **CRUD Operations** for blog posts (Create, Read, Update, Delete)
- **Author Restrictions** - users can only edit/delete their own posts
- **Post Categories** with many-to-many relationships
- **Like/Dislike System** for posts with real-time counts

### 🎨 User Interface
- **Modern Design** with gradient backgrounds and glass morphism effects
- **Responsive Layout** that works on desktop, tablet, and mobile
- **Professional Profile Pages** with Instagram-inspired design
- **Interactive Elements** with smooth animations and hover effects
- **Bootstrap Integration** for consistent styling

### 💬 Social Features
- **Comment System** for posts with real-time updates
- **Follow/Unfollow** functionality across all pages
- **Social Statistics** with clickable follower/following counts
- **User Discovery** through profile links and navigation

### 🏷️ Content Organization
- **Categories & Tags** system for post organization
- **Search & Filter** capabilities by categories
- **Post Statistics** showing likes, comments, and views
- **Recent Posts** display with enhanced cards

## 🛠️ Technology Stack

### Backend
- **Flask** - Python web framework
- **SQLAlchemy ORM** - Database object-relational mapping
- **SQLite** - Lightweight database
- **Werkzeug** - Password hashing and security utilities
- **UUID** - Unique file naming for uploads

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Custom styling with animations and transitions
- **JavaScript** - Interactive functionality
- **Bootstrap 5** - Responsive UI framework
- **Quill.js** - Rich text editor
- **Font Awesome** - Icon library

### Database Models
- **User** - User accounts with profile information
- **Post** - Blog posts with rich content
- **Comment** - Post comments system
- **Category** - Post categorization
- **PostLike** - Like/dislike system
- **Follow** - User follow relationships

## 📦 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd blog_project
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install Flask Flask-SQLAlchemy Werkzeug
```

### 4. Run the Application
```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`

## 🚀 Usage Guide

### Getting Started
1. **Register** a new account or **login** with existing credentials
2. **Create your profile** by adding a profile picture, bio, and personal information
3. **Start blogging** by creating your first post using the rich text editor
4. **Explore** other users' profiles and posts
5. **Follow** interesting users to see their content in your feed

### Creating Posts
1. Navigate to **"Create Post"** from the main menu
2. Add a **title** and **content** using the rich text editor
3. **Upload images** directly in the editor or use the dedicated image upload section
4. Select **categories** to organize your post
5. **Publish** your post to make it visible to other users

### Profile Management
1. Click on your **username** in the navigation to access your profile
2. **Edit your profile** to update your information, bio, or profile picture
3. View your **posts, followers, and following** counts
4. Click on **followers/following** numbers to see user lists
5. **Manage your posts** from the "My Blogs" section

### Social Features
1. **Follow users** by clicking the "Follow" button on their profiles or posts
2. **Like posts** using the heart button on any blog post
3. **Comment** on posts to engage with the community
4. **Discover** new content through categories and user profiles

## 📁 Project Structure

```
blog_project/
├── app.py                 # Main Flask application
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── instance/
│   └── blog.db           # SQLite database
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   ├── images/
│   │   └── default-avatar.svg
│   └── uploads/          # User uploaded files
└── templates/
    ├── base.html         # Base template
    ├── home.html         # Home page
    ├── posts.html        # All posts page
    ├── post_detail.html  # Individual post view
    ├── create_post.html  # Post creation form
    ├── edit_post.html    # Post editing form
    ├── profile.html      # User profile page
    ├── edit_profile.html # Profile editing form
    ├── my_blogs.html     # User's own posts
    ├── categories.html   # Categories page
    ├── login.html        # Login form
    └── register.html     # Registration form
```

## 🎨 Customization

### Styling
- Modify `static/css/style.css` to customize the appearance
- Update CSS variables for consistent theming
- Add new animations and transitions as needed

### Features
- Add new routes in `app.py` for additional functionality
- Extend database models in `models.py` for new features
- Create new templates for additional pages

### Configuration
- Update Flask configuration in `app.py`
- Modify upload settings and file size limits
- Adjust database settings as needed

## 🔒 Security Features

- **Password Hashing** using Werkzeug's secure password utilities
- **Session Management** for user authentication
- **File Upload Security** with allowed extensions and size limits
- **Input Validation** for forms and user data
- **SQL Injection Protection** through SQLAlchemy ORM

## 📱 Responsive Design

The application is fully responsive and optimized for:
- **Desktop** (1200px and above)
- **Tablet** (768px to 1199px)
- **Mobile** (below 768px)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

If you encounter any issues or have questions:
1. Check the console logs for error messages
2. Ensure all dependencies are properly installed
3. Verify the database is created correctly
4. Check that all required directories exist

## 🎯 Future Enhancements

Potential features for future development:
- **Email Notifications** for follows and comments
- **Advanced Search** functionality
- **Post Scheduling** and drafts
- **Image Galleries** and media management
- **API Endpoints** for mobile app integration
- **Admin Dashboard** for content moderation
- **Social Login** integration (Google, Facebook)
- **Post Analytics** and insights

## 👨‍💻 Author

Built with ❤️ using Flask and modern web technologies.

---

**Happy Blogging! 🚀**