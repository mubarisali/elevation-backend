from rest_framework import serializers
from .models import BlogPost, Category, ContactInquiry


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model  = Category
        fields = ['id', 'name']


class BlogPostSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category      = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    date          = serializers.SerializerMethodField()
    image         = serializers.SerializerMethodField()  # returns best image

    class Meta:
        model  = BlogPost
        fields = [
            'id', 'title', 'slug', 'excerpt', 'content',
            'image', 'image_url',
            'category', 'category_name',
            'author', 'read_time', 'date',
            'created_at', 'published',
        ]
        read_only_fields = ['slug', 'created_at']

    def get_date(self, obj):
        return obj.created_at.strftime('%B %d, %Y')

    def get_image(self, obj):
        """Returns uploaded image URL or external URL"""
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return obj.image_url or ""


class ContactInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model  = ContactInquiry
        fields = ['id', 'name', 'email', 'phone', 'message', 'interest', 'source', 'created_at', 'is_read']
        read_only_fields = ['id', 'created_at', 'is_read']