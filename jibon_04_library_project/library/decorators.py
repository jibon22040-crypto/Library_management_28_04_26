from django.http import HttpResponseForbidden

def superuser_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        return HttpResponseForbidden("Only superuser can access this page")
    return wrapper