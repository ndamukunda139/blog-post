from django.apps import AppConfig


class BlogConfig(AppConfig):
    name = 'blog'

from django.apps import AppConfig

class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'

    def ready(self):
        import blog.signals