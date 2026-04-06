from django.urls import path
from . import views
urlpatterns=[
    path('', views.show_all_news, name='show_all_news'),
    path('news/<int:pk>', views.news_detail, name='news'),
    path('newses/', views.add_news, name='add_news'),
    path('update/<int:pk>/',views.update_news,name='update'),
    path('delete/<int:pk>/',views.delete_news,name='delete'),
    path('newsList/', views.newsList, name='newsList'),
    path('newsDelete/<int:id>/', views.newsDelete, name='newsDelete'),
    path('EditNews/<int:pk>/', views.EditNews, name='EditNews'),
    path('newsJson/<int:pk>/', views.newsDetailsJson, name='newsDetailsJson'),
    path('add_news1/', views.add_news1, name='add_news1'),
    path('search/',views.searchBar,name='search'),
]