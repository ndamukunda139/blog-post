from django.contrib import admin
from .models import Post, Profile, Comment, Tag

# Register Post with tags support
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'get_tags')
    list_filter = ('published_date', 'author', 'tags')
    search_fields = ('title', 'content')
    filter_horizontal = ('tags',)
    
    def get_tags(self, obj):
        return ', '.join([tag.name for tag in obj.tags.all()])
    get_tags.short_description = 'Tags'

# Register Tag model
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_post_count')
    search_fields = ('name',)
    ordering = ('name',)
    
    def get_post_count(self, obj):
        return obj.posts.count()
    get_post_count.short_description = 'Number of Posts'

# Register other models
admin.site.register(Profile)
admin.site.register(Comment)
