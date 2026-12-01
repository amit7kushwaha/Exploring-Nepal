from django.shortcuts import redirect

EXEMPT = ("/accounts/", "/admin/", "/static/")

class LoginRequiredMiddleware:
    """Send anonymous visitors to the login page; everything else needs login."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.user.is_authenticated and not request.path.startswith(EXEMPT):
            return redirect(f"/accounts/login/?next={request.path}")
        return self.get_response(request)
