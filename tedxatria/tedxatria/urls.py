from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", include("admin_panel.urls")),  # Custom admin panel
    path('ticketbook/', include('ticketbook.urls')),  # Includes ticketbook app URLs
    path('seatselect/', include('seatselect.urls')),
    path("django-admin/", admin.site.urls),
    path("",include("content.urls")),
]

# Serve media files (QR codes) during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
