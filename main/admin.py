from django.contrib import admin
from django.utils.html import format_html
from .models import BlogPost, Category, ContactInquiry


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display  = ['name']
    search_fields = ['name']


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display        = ['title', 'category', 'author', 'published', 'image_preview', 'created_at']
    list_filter         = ['published', 'category']
    search_fields       = ['title', 'author', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields     = ['created_at', 'updated_at', 'image_preview']
    list_editable       = ['published']

    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'excerpt', 'content')
        }),
        ('Image', {
            'description': 'Upload an image file OR paste an external URL. Uploaded file takes priority.',
            'fields': ('image', 'image_preview', 'image_url'),
        }),
        ('Meta', {
            'fields': ('category', 'author', 'read_time', 'published')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def image_preview(self, obj):
        src = obj.get_image()
        if src:
            return format_html(
                '<img src="{}" style="height:80px;width:120px;object-fit:cover;border-radius:4px;" />',
                src
            )
        return "No image"
    image_preview.short_description = "Preview"


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display    = ['name', 'email', 'phone', 'interest', 'source', 'is_read', 'created_at']
    list_filter     = ['is_read', 'interest']
    search_fields   = ['name', 'email', 'phone']
    list_editable   = ['is_read']
    readonly_fields = ['created_at']

    fieldsets = (
        ('Contact Details', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Inquiry', {
            'fields': ('message', 'interest', 'source', 'is_read')
        }),
        ('Timestamp', {
            'fields': ('created_at',),
        }),
    )