from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    # path("", include("config.routing.web")),
    # path("api/", include("config.routing.api")),
]


# Melayani file media (foto upload, dll) saat development lokal.
# Di production, tugas ini diambil alih oleh Nginx.
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

#     from apps.core.views import custom_403, custom_404, custom_500
#     from debug_toolbar.toolbar import debug_toolbar_urls

#     # Ini digunakan untuk mengetes errors dan django_debug_toolbar
#     urlpatterns += [
#         path("test-404/", custom_404, {"exception": Exception("Test 404")}),
#         path("test-500/", custom_500),
#         path("test-403/", custom_403, {"exception": Exception("Test 403")}),
#     ] + debug_toolbar_urls()

# Aktifkan setelah file apps/core/views.py dibuat
# handler404 = "apps.core.views.custom_404"
# handler500 = "apps.core.views.custom_500"
# handler403 = "apps.core.views.custom_403"
