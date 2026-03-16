from django.db import models
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name


class BlogPost(models.Model):
    title      = models.CharField(max_length=255)
    slug       = models.SlugField(max_length=255, unique=True, blank=True)
    excerpt    = models.TextField()
    content    = CKEditor5Field(
                    config_name='default',
                    help_text="Rich text editor — supports headings, bold, images, tables, etc."
                 )

    # Both image upload AND image URL supported
    image      = models.ImageField(
                    upload_to='blog/',
                    blank=True,
                    null=True,
                    help_text="Upload an image file"
                 )
    image_url  = models.URLField(
                    max_length=500,
                    blank=True,
                    help_text="OR paste an external image URL (e.g. Unsplash)"
                 )

    category   = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts')
    author     = models.CharField(max_length=150)
    read_time  = models.CharField(max_length=50, default='3 min read')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published  = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while BlogPost.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_image(self):
        """Returns the best available image — uploaded file first, then URL"""
        if self.image:
            return self.image.url
        return self.image_url or ""

    def __str__(self):
        return self.title


class ContactInquiry(models.Model):
    name       = models.CharField(max_length=150)
    email      = models.EmailField()
    phone      = models.CharField(max_length=30, blank=True)
    message    = models.TextField(blank=True)
    interest   = models.CharField(max_length=100, blank=True)
    source     = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read    = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Contact Inquiries"

    def __str__(self):
        return f"{self.name} — {self.email}"