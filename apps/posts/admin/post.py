from django.contrib import admin

from ..models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user', 'category','is_approved', 'created_at')
    list_filter = ('category', 'created_at', 'is_approved')
    search_fields = ('title', 'content')