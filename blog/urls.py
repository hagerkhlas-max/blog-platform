from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # Posts
    path('', views.post_list, name='post_list'),
    path('feed/', views.feed, name='feed'),
    path('search/', views.post_search, name='post_search'),
    path('posts/<int:post_id>/', views.post_detail, name='post_detail'),
    path('posts/new/', views.post_create, name='post_create'),
    path('posts/<int:post_id>/edit/', views.post_update, name='post_update'),
    path('posts/<int:post_id>/delete/', views.post_delete, name='post_delete'),

    # Interactions
    path('posts/<int:post_id>/like/', views.post_like, name='post_like'),
    path('posts/<int:post_id>/comment/', views.post_comment, name='post_comment'),
    path('comments/<int:comment_id>/delete/', views.comment_delete, name='comment_delete'),
]