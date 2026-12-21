from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/expenses/', permanent=False)),
    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='expenses/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('expenses/', views.expense_list, name='expense_list'),

    path('add/', views.add_expense, name='add_expense'),
    path('api/expenses/', views.expense_api, name='expense_api'),
    path(
    'edit/<int:pk>/',
    views.edit_expense,
    name='edit_expense'
),
path(
    'delete/<int:pk>/',
    views.delete_expense,
    name='delete_expense'
),
]
