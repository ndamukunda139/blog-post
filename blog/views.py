from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import login
from .forms import CustomUserCreationForm, PostCreationForm, PostUpdateForm
from django.contrib.auth import login
from .forms import CustomUserCreationForm, ProfileUpdateForm, UserUpdateForm, CommentForm
from django.contrib.auth.decorators import login_required
from .models import Profile
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth import logout as auth_logout


# Custom login view to show a success message on login
class CustomLoginView(LoginView):
    template_name = 'blog/login.html'
    
    def form_valid(self, form):
        # Log the user in and redirect explicitly to posts list
        user = form.get_user()
        login(self.request, user)
        messages.success(self.request, f"Welcome back, {user.username}!")
        return redirect(reverse_lazy('post-list'))
    
    def get_success_url(self):
        # redirect to posts list after successful login
        try:
            return reverse('post-list')
        except Exception:
            return super().get_success_url()


# Custom logout view - function-based to avoid LogoutView method restrictions
def logout_view(request):
    auth_logout(request)
    messages.success(request, "You have successfully logged out.")
    return redirect('login')

# Registration view
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}! Your account was created.")
            return redirect('post-list')  # redirect to posts list after registration
    else:
        form = CustomUserCreationForm()

    # Always return something here
    return render(request, 'blog/register.html', {'form': form})

# Profile view 
@login_required
def profile(request):
    if request.method == 'GET':

        # Ensure profile exists
        user = request.user
        profile, created = Profile.objects.get_or_create(user=request.user)
        return render(request, 'blog/profile.html', 
                     {
                        'user': user, 
                        'profile': profile
                     })
    return f'Method not allowed'

# Editing profile view
@login_required
def edit_profile(request):
    user = request.user
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if user_form.is_valid() and profile_form.is_valid:
            user_form.save()
            profile_form.save()
            return redirect('profile') # # back to profile view
    else:
        user_form = UserUpdateForm(instance=user)
        profile_form = ProfileUpdateForm(instance=profile)
    return render(request, 'blog/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

# display all post view
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse
from .models import Post, Comment, Tag
from django.contrib import messages

class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    ordering = ['-published_date']

# Show a single post
class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'

    # Comment form handling
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = Comment.objects.filter(post=self.object).order_by('-created_at')
        context['form'] = CommentForm()
        return context
    
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.author = request.user
            
            # Handle nested comments
            parent_id = request.POST.get('parent_id')
            if parent_id:
                try:
                    parent_comment = Comment.objects.get(pk=parent_id)
                    comment.parent = parent_comment
                except Comment.DoesNotExist:
                    pass
            
            comment.save()
            messages.success(request, "Comment added successfully!")
            return redirect('post-detail', pk=self.object.pk)
        context = self.get_context_data(form=form)
        return self.render_to_response(context)

# Create a new post
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostCreationForm
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, "Post created successfully!")
        return super().form_valid(form)

# Update an existing post
class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostUpdateForm
    template_name = 'blog/post_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # use the correct timestamp field name from Comment model
        context['comments'] = Comment.objects.filter(post=self.object).order_by('-created_at')
        context['form'] = CommentForm()
        return context
    
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.author = request.user
            comment.save()
            messages.success(request, "Comment added successfully!")
            return redirect('post-detail', pk=self.object.pk)
        context = self.get_context_data(form=form)
        return self.render_to_response(context)
    
    def test_func(self):
        post = self.get_object()
        # Allow the author or staff/superuser to edit
        return self.request.user == post.author or self.request.user.is_staff or self.request.user.is_superuser

# Delete a post
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('post-list')  # redirect to list after deletion

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Post deleted successfully!")
        return super().delete(request, *args, **kwargs)

    def test_func(self):
        post = self.get_object()
        # allow the author or staff/superuser to delete
        return self.request.user == post.author or self.request.user.is_staff or self.request.user.is_superuser

# Update a comment
class CommentUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Comment
    form_class = CommentForm
    template_name = 'blog/comment_form.html'

    def form_valid(self, form):
        messages.success(self.request, "Comment updated successfully!")
        return super().form_valid(form)

    def test_func(self):
        comment = self.get_object()
        # allow the author or staff/superuser to update
        return self.request.user == comment.author or self.request.user.is_staff or self.request.user.is_superuser

# Delete comment
class CommentDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Comment
    template_name = 'blog/comment_confirm_delete.html'

    def get_success_url(self):
        post = self.object.post
        messages.success(self.request, "Comment deleted successfully!")
        return reverse_lazy('post-detail', kwargs={'pk': post.pk})

    def test_func(self):
        comment = self.get_object()
        # allow the author or staff/superuser to delete
        return self.request.user == comment.author or self.request.user.is_staff or self.request.user.is_superuser

# Create a new comment
class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'blog/comment_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.post_id = self.kwargs['post_id']  # link to post
        messages.success(self.request, "Comment added successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        # Redirect back to the post detail page after comment creation
        return reverse('post-detail', kwargs={'pk': self.kwargs['post_id']})

# Search view
from django.db.models import Q

def search_posts(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__name__icontains=query)   # taggit integration
        ).distinct()
    return render(request, 'blog/search_results.html', {'results': results, 'query': query})



from django.views.generic import ListView


class PostByTagListView(ListView):
    """ListView to display posts for a given tag slug (uses tag name as slug).

    Notes:
    - The project does not currently store a slug field on Tag, so we treat
      the incoming `tag_slug` URL part as a case-insensitive tag name.
    - This keeps URLs human-friendly without requiring a DB migration.
    """
    model = Post
    template_name = 'blog/tagged_posts.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        tag_slug = self.kwargs.get('tag_slug')
        if not tag_slug:
            return Post.objects.none()
        try:
            tag = Tag.objects.get(name__iexact=tag_slug)
            return tag.posts.all()
        except Tag.DoesNotExist:
            return Post.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag_slug = self.kwargs.get('tag_slug')
        try:
            context['tag'] = Tag.objects.get(name__iexact=tag_slug)
        except Tag.DoesNotExist:
            context['tag'] = None
            context['error'] = 'Tag not found'
        return context


def tagged_posts(request, tag_id):
    try:
        tag = Tag.objects.get(pk=tag_id)
        posts = tag.posts.all()
        return render(request, 'blog/tagged_posts.html', {'posts': posts, 'tag': tag})
    except Tag.DoesNotExist:
        return render(request, 'blog/tagged_posts.html', {'posts': [], 'tag': None, 'error': 'Tag not found'})