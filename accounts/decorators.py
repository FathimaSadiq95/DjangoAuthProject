from django.shortcuts import redirect
from django.contrib import messages


def role_required(allowed_roles):

    def decorator(view_func):

        def wrapper(request, *args, **kwargs):

            if request.user.role in allowed_roles:
                  return view_func(request, *args, **kwargs)

            messages.error(
                request,
                "You don't have permission to access this page."
            )

            return redirect('dashboard')

        return wrapper

    return decorator