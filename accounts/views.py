
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .decorators import role_required
from .models import CustomUser
from .forms import (
    RegistrationForm,
    ProfileUpdateForm,
    AdminUserCreationForm,
    AdminUserUpdateForm
)


def register_view(request):

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Registration successful! You can now log in.'
            )
            return redirect('login')

    else:
        form = RegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )
@login_required
@role_required(['ADMIN'])
def admin_dashboard_view(request):

    return render(
        request,
        'accounts/admin_dashboard.html'
    )

@login_required
@role_required(['ADMIN', 'MANAGER', 'EMPLOYEE'])
def dashboard_view(request):

    return render(
        request,
        'accounts/dashboard.html',
        {'user': request.user}
    )


def logout_view(request):

    logout(request)

    return redirect('login')

@login_required
def profile_view(request):

    if request.method == 'POST':
        form = ProfileUpdateForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your profile has been updated successfully."
            )
            return redirect('profile')

    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(
        request,
        'accounts/profile.html',
        {'form': form}
    )

@login_required
@role_required(['MANAGER'])
def manager_dashboard_view(request):

    return render(
        request,
        'accounts/manager_dashboard.html'
    )

@login_required
@role_required(['ADMIN'])
def manage_users_view(request):

    users = CustomUser.objects.all().order_by('id')

    return render(
        request,
        'accounts/manage_users.html',
        {'users': users}
    )

@login_required
@role_required(['ADMIN'])
def add_user_view(request):

    if request.method == 'POST':
        form = AdminUserCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "New user created successfully."
            )

            return redirect('manage_users')

    else:
        form = AdminUserCreationForm()

    return render(
        request,
        'accounts/add_user.html',
        {'form': form}
    )

@login_required
@role_required(['ADMIN'])
def edit_user_view(request, user_id):

    user = get_object_or_404(CustomUser, id=user_id)

    if request.method == 'POST':
        form = AdminUserUpdateForm(request.POST, instance=user)

        if form.is_valid():
            form.save()
            messages.success(request, "User details updated successfully.")
            return redirect('manage_users')

    else:
        form = AdminUserUpdateForm(instance=user)

    return render(
        request,
        'accounts/edit_user.html',
        {'form': form, 'user_account': user}
    )



    


