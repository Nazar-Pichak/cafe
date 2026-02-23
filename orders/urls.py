from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('table/<int:table_id>/', views.table_detail, name='table_detail'),
    path('staff/', views.staff_dashboard, name='staff_dashboard'),

]

urlpatterns += [
    path("login/", auth_views.LoginView.as_view(template_name="orders/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
]