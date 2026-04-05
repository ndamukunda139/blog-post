from django.urls import path
from . import views
from .views import (
    CustomLoginView,
    PostListView, PostDetailView, PostCreateView,
    PostUpdateView, PostDeleteView, CommentUpdateView, CommentDeleteView,
    search_posts, tagged_posts, PostByTagListView
)
from django.contrib import messages


urlpatterns = [
    # Login and Logout urls
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Registration, Profile and Edit_profile urls
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),


    # Post URLs
    path('posts/', PostListView.as_view(), name='post-list'), # List all posts
    path('post/new/', PostCreateView.as_view(), name='post-create'), # Create a new post
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'), # View a single post
    path('post/<int:pk>/update/', PostUpdateView.as_view(), name='post-update'),  # Edit a post
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'), # Delete a post


    # Comment URLs 
    path('post/<int:pk>/comments/new/', PostDetailView.as_view(), name='comment-create'),
    path('comment/<int:pk>/update/', CommentUpdateView.as_view(), name='comment-update'),  # Edit a comment
    path('comment/<int:pk>/delete/', CommentDeleteView.as_view(), name='comment-delete'), # Delete a comment

    # Search URL
    path('search/', search_posts, name='post-search'),
    path('tags/<int:tag_id>/', tagged_posts, name='tagged-posts'),
    path('tags/<slug:tag_slug>/', PostByTagListView.as_view(), name='posts-by-tag'),

]