from django.urls import path

from . import views

urlpatterns = [
    path("", views.blog_index, name="blog_index"),
    path("post/<int:pk>/", views.blog_detail, name="blog_detail"),
    path("post/", views.CreatePost.as_view(), name="post-create"),
    path("visit/", views.CreateVisit.as_view(), name="blog_visit"),
]
