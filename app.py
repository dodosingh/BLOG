from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify, send_from_directory
from models import db, User, Post, Comment, Category, PostLike, Follow
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import os
import uuid

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Create upload directory if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize database
db.init_app(app)

# Create tables and initialize default categories
with app.app_context():
    db.create_all()
    
    # Create default categories if they don't exist
    if Category.query.count() == 0:
        default_categories = [
            Category(name='Technology', description='Posts about technology and programming'),
            Category(name='Lifestyle', description='Posts about lifestyle and personal experiences'),
            Category(name='Travel', description='Posts about travel and adventures'),
            Category(name='Food', description='Posts about food and cooking'),
            Category(name='Health', description='Posts about health and wellness'),
            Category(name='Education', description='Posts about learning and education')
        ]
        for category in default_categories:
            db.session.add(category)
        db.session.commit()

# Helper function to check if user is logged in
def is_logged_in():
    return 'user_id' in session

# Helper function to get current user
def get_current_user():
    if is_logged_in():
        return User.query.get(session['user_id'])
    return None

# Routes
@app.route('/')
def home():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('home.html', posts=posts, current_user=get_current_user())

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'error')
            return render_template('register.html')
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            flash('Logged in successfully!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('Logged out successfully!', 'success')
    return redirect(url_for('home'))

@app.route('/posts')
def posts():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('posts.html', posts=posts, current_user=get_current_user())

@app.route('/post/<int:id>')
def post_detail(id):
    post = Post.query.get_or_404(id)
    comments = Comment.query.filter_by(post_id=id).order_by(Comment.created_at.asc()).all()
    current_user_obj = get_current_user()
    
    # Check if current user is following the post author
    is_following_author = False
    if current_user_obj and current_user_obj.id != post.user_id:
        # Refresh the current user object to get latest follow status
        db.session.refresh(current_user_obj)
        is_following_author = current_user_obj.is_following(post.author)
    
    return render_template('post_detail.html', 
                         post=post, 
                         comments=comments, 
                         current_user=current_user_obj,
                         is_following_author=is_following_author)

@app.route('/create', methods=['GET', 'POST'])
def create_post():
    if not is_logged_in():
        flash('Please log in to create a post.', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        category_ids = request.form.getlist('categories')
        
        post = Post(title=title, content=content, user_id=session['user_id'])
        
        # Add selected categories
        if category_ids:
            categories = Category.query.filter(Category.id.in_(category_ids)).all()
            post.categories = categories
        
        db.session.add(post)
        db.session.commit()
        
        flash('Post created successfully!', 'success')
        return redirect(url_for('post_detail', id=post.id))
    
    categories = Category.query.all()
    return render_template('create_post.html', current_user=get_current_user(), categories=categories)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_post(id):
    if not is_logged_in():
        flash('Please log in to edit posts.', 'error')
        return redirect(url_for('login'))
    
    post = Post.query.get_or_404(id)
    
    # Check if current user is the author
    if post.user_id != session['user_id']:
        flash('You can only edit your own posts!', 'error')
        return redirect(url_for('post_detail', id=id))
    
    if request.method == 'POST':
        post.title = request.form['title']
        post.content = request.form['content']
        category_ids = request.form.getlist('categories')
        
        # Update categories
        if category_ids:
            categories = Category.query.filter(Category.id.in_(category_ids)).all()
            post.categories = categories
        else:
            post.categories = []
        
        db.session.commit()
        
        flash('Post updated successfully!', 'success')
        return redirect(url_for('post_detail', id=post.id))
    
    categories = Category.query.all()
    return render_template('edit_post.html', post=post, current_user=get_current_user(), categories=categories)

@app.route('/delete/<int:id>')
def delete_post(id):
    if not is_logged_in():
        flash('Please log in to delete posts.', 'error')
        return redirect(url_for('login'))
    
    post = Post.query.get_or_404(id)
    
    # Check if current user is the author
    if post.user_id != session['user_id']:
        flash('You can only delete your own posts!', 'error')
        return redirect(url_for('post_detail', id=id))
    
    db.session.delete(post)
    db.session.commit()
    
    flash('Post deleted successfully!', 'success')
    return redirect(url_for('home'))

@app.route('/comment/<int:post_id>', methods=['POST'])
def add_comment(post_id):
    if not is_logged_in():
        flash('Please log in to comment.', 'error')
        return redirect(url_for('login'))
    
    content = request.form['content']
    
    if content.strip():
        comment = Comment(content=content, post_id=post_id, user_id=session['user_id'])
        db.session.add(comment)
        db.session.commit()
        flash('Comment added successfully!', 'success')
    else:
        flash('Comment cannot be empty!', 'error')
    
    return redirect(url_for('post_detail', id=post_id))

@app.route('/like/<int:post_id>/<action>')
def like_post(post_id, action):
    if not is_logged_in():
        flash('Please log in to like posts.', 'error')
        return redirect(url_for('login'))
    
    post = Post.query.get_or_404(post_id)
    user_id = session['user_id']
    
    # Check if user already liked/disliked this post
    existing_like = PostLike.query.filter_by(post_id=post_id, user_id=user_id).first()
    
    if action == 'like':
        like_value = True
    elif action == 'dislike':
        like_value = False
    elif action == 'remove':
        if existing_like:
            db.session.delete(existing_like)
            db.session.commit()
            flash('Your reaction has been removed.', 'success')
        return redirect(url_for('post_detail', id=post_id))
    else:
        flash('Invalid action.', 'error')
        return redirect(url_for('post_detail', id=post_id))
    
    if existing_like:
        if existing_like.like == like_value:
            # User clicked the same reaction, remove it
            db.session.delete(existing_like)
            flash('Your reaction has been removed.', 'success')
        else:
            # User changed their reaction
            existing_like.like = like_value
            flash('Your reaction has been updated.', 'success')
    else:
        # New reaction
        new_like = PostLike(post_id=post_id, user_id=user_id, like=like_value)
        db.session.add(new_like)
        reaction_text = 'liked' if like_value else 'disliked'
        flash(f'You {reaction_text} this post.', 'success')
    
    db.session.commit()
    return redirect(url_for('post_detail', id=post_id))

@app.route('/category/<int:category_id>')
def posts_by_category(category_id):
    category = Category.query.get_or_404(category_id)
    posts = Post.query.filter(Post.categories.contains(category)).order_by(Post.created_at.desc()).all()
    return render_template('posts_by_category.html', posts=posts, category=category, current_user=get_current_user())

@app.route('/categories')
def categories():
    categories = Category.query.all()
    return render_template('categories.html', categories=categories, current_user=get_current_user())

@app.route('/my-blogs')
def my_blogs():
    if not is_logged_in():
        flash('Please log in to view your blogs.', 'error')
        return redirect(url_for('login'))
    
    user_posts = Post.query.filter_by(user_id=session['user_id']).order_by(Post.created_at.desc()).all()
    return render_template('my_blogs.html', posts=user_posts, current_user=get_current_user())

@app.route('/upload-image', methods=['POST'])
def upload_image():
    if not is_logged_in():
        return jsonify({'error': 'Please log in to upload images'}), 401
    
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        # Generate unique filename
        filename = str(uuid.uuid4()) + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Return the URL for the uploaded image
        image_url = url_for('uploaded_file', filename=filename)
        return jsonify({'url': image_url})
    
    return jsonify({'error': 'Invalid file type. Please upload PNG, JPG, JPEG, GIF, or WEBP images.'}), 400

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/profile')
def profile():
    if not is_logged_in():
        flash('Please log in to view your profile.', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    return redirect(url_for('user_profile', username=user.username))

@app.route('/profile/<username>')
def user_profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    current_user_obj = get_current_user()
    
    # Get user's posts
    posts = Post.query.filter_by(user_id=user.id).order_by(Post.created_at.desc()).all()
    
    # Check if current user is following this user
    is_following = False
    if current_user_obj and current_user_obj.id != user.id:
        # Refresh the current user object to get latest follow status
        db.session.refresh(current_user_obj)
        is_following = current_user_obj.is_following(user)
    
    return render_template('profile.html', 
                         user=user, 
                         posts=posts, 
                         current_user=current_user_obj,
                         is_following=is_following)

@app.route('/edit-profile', methods=['GET', 'POST'])
def edit_profile():
    if not is_logged_in():
        flash('Please log in to edit your profile.', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        user.full_name = request.form['full_name']
        user.bio = request.form['bio']
        
        # Handle profile picture upload
        if 'profile_picture' in request.files:
            file = request.files['profile_picture']
            if file and file.filename != '' and allowed_file(file.filename):
                # Delete old profile picture if it's not the default
                if user.profile_picture != 'static/images/default-avatar.svg':
                    old_file_path = os.path.join('static', user.profile_picture)
                    if os.path.exists(old_file_path):
                        os.remove(old_file_path)
                
                # Save new profile picture
                filename = str(uuid.uuid4()) + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)
                # Store web-friendly path
                user.profile_picture = f"uploads/{filename}"
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('user_profile', username=user.username))
    
    return render_template('edit_profile.html', user=user, current_user=get_current_user())

@app.route('/follow/<int:user_id>')
def follow_user(user_id):
    if not is_logged_in():
        flash('Please log in to follow users.', 'error')
        return redirect(url_for('login'))
    
    user_to_follow = User.query.get_or_404(user_id)
    current_user_obj = get_current_user()
    
    if current_user_obj.id == user_to_follow.id:
        flash('You cannot follow yourself.', 'error')
        # Redirect back to referring page or profile
        referrer = request.referrer
        if referrer and 'profile' in referrer:
            return redirect(referrer)
        return redirect(url_for('user_profile', username=user_to_follow.username))
    
    current_user_obj.follow(user_to_follow)
    db.session.commit()
    flash(f'You are now following {user_to_follow.username}!', 'success')
    
    # Redirect back to referring page or profile
    referrer = request.referrer
    if referrer and ('post/' in referrer or 'profile' in referrer):
        return redirect(referrer)
    return redirect(url_for('user_profile', username=user_to_follow.username))

@app.route('/unfollow/<int:user_id>')
def unfollow_user(user_id):
    if not is_logged_in():
        flash('Please log in to unfollow users.', 'error')
        return redirect(url_for('login'))
    
    user_to_unfollow = User.query.get_or_404(user_id)
    current_user_obj = get_current_user()
    
    current_user_obj.unfollow(user_to_unfollow)
    db.session.commit()
    flash(f'You unfollowed {user_to_unfollow.username}.', 'info')
    
    # Redirect back to referring page or profile
    referrer = request.referrer
    if referrer and ('post/' in referrer or 'profile' in referrer):
        return redirect(referrer)
    return redirect(url_for('user_profile', username=user_to_unfollow.username))

if __name__ == '__main__':
    app.run(debug=True)
