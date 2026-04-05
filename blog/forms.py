from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.forms import widgets
from .models import Profile, Post, Comment, Tag


# Custom Tag Widget
class TagWidget(widgets.CheckboxSelectMultiple):
    """Custom widget for selecting tags with improved display"""
    template_name = 'django/forms/widgets/checkbox_select.html'
    
    def __init__(self, attrs=None):
        super().__init__(attrs)
        self.attrs.update({
            'class': 'tag-checkbox-group',
            'style': 'display: flex; flex-wrap: wrap; gap: 10px;'
        })

#User Forms
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def save(self, commit =True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


# Profile form
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'avatar'] 

# Post Forms
class PostCreationForm(forms.ModelForm):
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        widget=TagWidget(),
        required=False
    )
    
    class Meta:
        model = Post
        fields = ['title', 'content', 'tags']

    def save(self, commit=True):
        post = super().save(commit=False)
        if commit:
            post.save()
            self.save_m2m()
        return post


    
class PostUpdateForm(forms.ModelForm):
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        widget=TagWidget(),
        required=False
    )
    
    class Meta:
        model = Post
        fields = ['title', 'content', 'tags']
        
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise forms.ValidationError("Title must be at least 5 characters long.")
        return title


# Comment Forms
class CommentForm(forms.ModelForm):
    class Meta: 
        model = Comment 
        fields = ['content']