from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def custom_404(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Halaman 404 kustom."""
    return render(request, "errors/404.html", status=404)


def custom_500(request: HttpRequest) -> HttpResponse:
    """Halaman 500 kustom."""
    return render(request, "errors/500.html", status=500)


def custom_403(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Halaman 403 kustom."""
    return render(request, "errors/403.html", status=403)
