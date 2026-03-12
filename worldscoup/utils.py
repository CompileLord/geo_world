from django.utils.translation import activate
from functools import wraps

class LanguageMixin:
    """Mixin to handle 'language' query parameter in class-based views."""
    def initial(self, request, *args, **kwargs):
        lang = request.GET.get('language')
        if lang:
            activate(lang)
        super().initial(request, *args, **kwargs)


def language_param(view_func):
    """Decorator to handle 'language' query parameter in function-based views."""
    @wraps(view_func)
    def wrapped_view(request, *args, **kwargs):
        lang = request.GET.get('language')
        if lang:
            activate(lang)
        return view_func(request, *args, **kwargs)
    return wrapped_view
