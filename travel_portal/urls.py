"""
URL configuration for travel_portal project.

Routes:
  /           → Login page (accounts app)
  /api/       → Auth API endpoints (register, login, logout, profile)
  /planner/   → Planner pages and API endpoints
  /admin/     → Django admin panel
"""

from django.contrib import admin
from django.urls import path, include
from accounts.views import LoginPageView

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Root URL → Login page
    path('', LoginPageView.as_view(), name='home'),

    # Auth API endpoints: /api/register/, /api/login/, /api/logout/, /api/profile/
    path('api/', include('accounts.urls')),

    # Planner app: /planner/, /planner/generate-plan/, /planner/ask-question/, etc.
    path('planner/', include('planner.urls')),
]
