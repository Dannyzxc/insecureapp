from django.urls import path
from . import views, profile

urlpatterns = [
    path('', views.home, name='blog_home'),
    path('search/', views.search, name='search'),
    path('login/', views.login_view, name='login'),
    # path('post/', views.view_post, name='view_post'),
    path('post/<int:id>/', views.view_post),
    path('comment/', views.add_comment)
]