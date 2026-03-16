from django.urls import path
from . import views

urlpatterns = [
    # Blog posts
    path('posts/',           views.BlogPostListCreateView.as_view(),  name='post-list-create'),
    path('posts/<slug:slug>/', views.BlogPostDetailView.as_view(),    name='post-detail'),

    # Categories
    path('categories/',      views.CategoryListView.as_view(),        name='category-list'),

    # Contact
    path('contact/',         views.ContactInquiryCreateView.as_view(), name='contact-create'),
    path('contact/list/',    views.ContactInquiryListView.as_view(),   name='contact-list'),
]