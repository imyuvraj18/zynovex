from django.urls import path
from core import views

app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('features/', views.feature, name='feature'),
    path('services/', views.service, name='service'),
    path('blog/', views.blogs, name='blog'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('team/', views.team, name='team'),
    path('team/<int:pk>/', views.team_detail, name='team_detail'),
    path('contact/', views.Contact_view, name='contact'),
    path('packages/', views.Package, name='package'),
    path('service/<str:slug>/', views.service_detail, name='service_detail'),
]
