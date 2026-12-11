from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect


def login_required_custom(view_func):
    # the login keeps the user id in the session, we don't use django's own auth
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.session.get('userid'):
            messages.error(request, 'Please log in to continue.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper


def role_required(*allowed_usertypes):
    # @role_required('Admin') or @role_required('Admin', 'Principal', 'Office')
    # only the allowed roles can open this page; other staff roles are blocked
    def decorator(view_func):
        @wraps(view_func)
        @login_required_custom
        def wrapper(request, *args, **kwargs):
            if request.session.get('usertypename') not in allowed_usertypes:
                messages.error(request, "You don't have permission to access that page.")
                return redirect('login')
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
