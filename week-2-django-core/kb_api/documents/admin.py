from django.contrib import admin
from .models import Category,Tag,Document
admin.site.register(Category)
admin.site.register(Tag)
@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'is_published', 'views', 'created_at')
    list_filter = ('is_published', 'category', 'tags', 'created_at')
    search_fields = ('title', 'body', 'author__username')
    ordering = ('-created_at',)


# Register your models here.
