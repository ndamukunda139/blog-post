# Django Blog Project

A full-featured blog application built with Django that allows users to create, read, update, and delete blog posts, comment on posts, and organize content with tags.

## Features

- **User Authentication**
  - User registration with custom form validation
  - Login and logout functionality
  - Password management

- **User Profiles**
  - User bio and avatar upload
  - Profile management
  - Profile view page

- **Blog Posts**
  - Create, read, update, and delete (CRUD) blog posts
  - Rich text content support
  - Auto-generated publication timestamps
  - Author attribution for each post
  - Post search functionality
  - Tag-based post organization and filtering

- **Comments & Discussions**
  - Comment on blog posts
  - Nested comment replies (threaded comments)
  - Comment editing and deletion
  - Comment creation timestamps and update tracking

- **Tags**
  - Tag posts for better organization
  - Filter and view posts by tags
  - Tag management with unique names

- **User Interface**
  - Responsive HTML templates
  - CSS styling for modern appearance
  - JavaScript functionality for enhanced interactivity

## Project Structure

```
django_blog/
├── manage.py                    # Django management command script
├── README.md                    # This file
├── blog/                        # Main blog application
│   ├── migrations/             # Database migration files
│   ├── templates/blog/         # HTML templates
│   ├── static/                 # Static files (CSS, JavaScript)
│   │   ├── css/styles.css
│   │   └── js/scripts.js
│   ├── models.py               # Database models (Post, Comment, Profile, Tag)
│   ├── views.py                # View logic and request handlers
│   ├── forms.py                # Form definitions
│   ├── urls.py                 # URL routing configuration
│   ├── admin.py                # Django admin configuration
│   ├── apps.py                 # App configuration
│   ├── signals.py              # Django signals for model operations
│   └── tests.py                # Test cases
└── django_blog/                # Project configuration
    ├── settings.py             # Django settings
    ├── urls.py                 # Main URL routing
    ├── asgi.py                 # ASGI configuration
    └── wsgi.py                 # WSGI configuration

```

## Installation

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Instructions

1. **Clone the repository** (or navigate to the project directory)
   ```bash
   cd django_blog
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install django pillow
   ```
   Note: The project uses `django-taggit` for tag management. Ensure it's installed:
   ```bash
   pip install django-taggit
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Blog: http://127.0.0.1:8000/posts/
   - Admin panel: http://127.0.0.1:8000/admin/

## Usage

### User Registration & Authentication

1. Click on "Register" to create a new account
2. Fill in username, password, and confirm password
3. After registration, you'll be automatically logged in
4. Use "Login" to sign in to an existing account
5. Use "Logout" to sign out

### Create a Blog Post

1. Log in to your account
2. Navigate to "New Post" or click "Create Post"
3. Fill in the post title and content
4. Add tags to organize your post
5. Click "Submit" to publish

### Comment on Posts

1. Navigate to a blog post detail page
2. Scroll to the comments section
3. Enter your comment and submit
4. Reply to other comments to create threaded discussions

### Manage Your Profile

1. Click on your profile or "Edit Profile"
2. Update your bio and upload an avatar
3. Save changes

### Search & Filter Posts

- Use the search bar to find posts by keywords
- Click on tags to filter posts by category
- Browse all posts on the main blog page

## Database Models

### Post
- `title` - Blog post title (max 200 characters)
- `content` - Full post content
- `published_date` - Auto-generated publication timestamp
- `author` - ForeignKey to User
- `tags` - ManyToMany relationship with Tag model

### Comment
- `post` - ForeignKey to Post
- `author` - ForeignKey to User
- `content` - Comment text
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp
- `parent` - Optional self-ForeignKey for nested replies

### Profile
- `user` - OneToOne relationship with User
- `bio` - User biography
- `avatar` - User profile image (uploaded to avatars/)

### Tag
- `name` - Unique tag name (max 50 characters)
- `created_at` - Creation timestamp

## URL Routes

| Route | Description |
|-------|-------------|
| `/register/` | User registration page |
| `/login/` | User login page |
| `/logout/` | User logout endpoint |
| `/profile/` | View user profile |
| `/edit_profile/` | Edit user profile |
| `/posts/` | List all blog posts |
| `/post/new/` | Create new blog post |
| `/post/<id>/` | View single blog post |
| `/post/<id>/update/` | Edit blog post |
| `/post/<id>/delete/` | Delete blog post |
| `/search/` | Search blog posts |
| `/tag/<tag>/` | View posts by tag |

## Technologies Used

- **Backend:** Django 6.0+
- **Database:** SQLite (default, can be configured)
- **Frontend:** HTML, CSS, JavaScript
- **Authentication:** Django's built-in authentication system
- **File Upload:** Pillow library for image handling
- **Tagging:** django-taggit library

## Configuration

### Settings
Key Django settings can be found in `django_blog/settings.py`:
- `DEBUG` - Enable/disable debug mode
- `ALLOWED_HOSTS` - Permitted hosts for the application
- `INSTALLED_APPS` - Registered applications
- `DATABASES` - Database configuration

### Static Files
Static files (CSS, JavaScript, images) are served from the `static/` directory within the blog app.

## Development

### Running Tests
```bash
python manage.py test
```

### Creating New Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Admin Panel
Access the Django admin panel at `/admin/` with superuser credentials to manage:
- Users and Groups
- Posts and Comments
- Tags
- Profiles

## Future Enhancements

- Email notifications for comments
- Post categories in addition to tags
- Like/upvote functionality
- Post scheduling and drafts
- Social sharing features
- Full-text search optimization
- Pagination improvements
- Post view counters

## Security Notes

⚠️ **Important:** This project should not be used in production with the current security settings. Before deploying:

1. Change `SECRET_KEY` to a secure random string
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS` appropriately
4. Use environment variables for sensitive settings
5. Set up proper HTTPS/SSL
6. Configure a production database (PostgreSQL recommended)
7. Review Django's security checklist

## Troubleshooting

### Database Issues
- If migrations fail, try: `python manage.py migrate --fake-initial`
- To reset the database: Delete `db.sqlite3` and run migrations again

### Static Files Not Loading
- Run: `python manage.py collectstatic`
- Check `STATIC_URL` and `STATIC_ROOT` settings

### Login/Permission Issues
- Clear browser cookies and cache
- Ensure user has appropriate permissions in Django admin

## License

This project is created for learning purposes.

## Support

For issues or questions, refer to the [Django Documentation](https://docs.djangoproject.com/) or check the project's code comments for additional implementation details.
