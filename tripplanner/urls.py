from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from users.auth_forms import (
    StyledAuthenticationForm,
    StyledPasswordChangeForm,
    StyledPasswordResetForm,
    StyledSetPasswordForm,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("homepage.urls")),
    path("users/", include("users.urls")),
    # Стандартные механизмы аутентификации Django (ПР14):
    # вход, выход, смена и восстановление пароля.
    path("auth/login/", auth_views.LoginView.as_view(
        authentication_form=StyledAuthenticationForm), name="login"),
    path("auth/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("auth/password_change/", auth_views.PasswordChangeView.as_view(
        form_class=StyledPasswordChangeForm), name="password_change"),
    path("auth/password_change/done/",
         auth_views.PasswordChangeDoneView.as_view(),
         name="password_change_done"),
    path("auth/password_reset/", auth_views.PasswordResetView.as_view(
        form_class=StyledPasswordResetForm), name="password_reset"),
    path("auth/password_reset/done/",
         auth_views.PasswordResetDoneView.as_view(),
         name="password_reset_done"),
    path("auth/reset/<uidb64>/<token>/",
         auth_views.PasswordResetConfirmView.as_view(
             form_class=StyledSetPasswordForm), name="password_reset_confirm"),
    path("auth/reset/done/",
         auth_views.PasswordResetCompleteView.as_view(),
         name="password_reset_complete"),
    path("trips/", include("trips.urls")),
    path("days/", include("days.urls")),
    path("events/", include("events.urls")),
]

handler404 = "homepage.views.page_not_found"

if "debug_toolbar" in settings.INSTALLED_APPS:
    urlpatterns += [path("__debug__/", include("debug_toolbar.urls"))]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
