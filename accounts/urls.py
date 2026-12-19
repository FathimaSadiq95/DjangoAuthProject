
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required

urlpatterns = [
path('', views.login_view, name='home'),

    path(
    'password-reset/',
    auth_views.PasswordResetView.as_view(
        template_name='accounts/password_reset.html'
    ),
    name='password_reset'
),

path(
    'password-reset/done/',
    auth_views.PasswordResetDoneView.as_view(
        template_name='accounts/password_reset_done.html'
    ),
    name='password_reset_done'
),

path(
    'reset/<uidb64>/<token>/',
    auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/password_reset_confirm.html'
    ),
    name='password_reset_confirm'
),

path(
    'reset/done/',
    auth_views.PasswordResetCompleteView.as_view(
        template_name='accounts/password_reset_complete.html'
    ),
    name='password_reset_complete'
),
path(
    'change-password/',
    login_required(
        auth_views.PasswordChangeView.as_view(
            template_name='accounts/password_change.html',
            success_url='/change-password/done/'
        )
    ),
    name='password_change'
),

path(
    'change-password/done/',
    auth_views.PasswordChangeDoneView.as_view(
        template_name='accounts/password_change_done.html'
    ),
    name='password_change_done'
),
path(
    'admin-dashboard/',
    views.admin_dashboard_view,
    name='admin_dashboard'
),

path(
    'manager-dashboard/',
    views.manager_dashboard_view,
    name='manager_dashboard'
),

path(
    'manage-users/',
    views.manage_users_view,
    name='manage_users'
),
path(
    'add-user/',
    views.add_user_view,
    name='add_user'
),
path(
    'edit-user/<int:user_id>/',
    views.edit_user_view,
    name='edit_user'
),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
]
