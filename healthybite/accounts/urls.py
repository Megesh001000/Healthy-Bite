from django.urls import path, reverse_lazy
from .import views
from django.contrib.auth import views as auth_views
app_name="accounts"
urlpatterns = [
    path("login/",views.logIn,name='login'),
    path('register/',views.register_v,name='register'),
    path('logout/',views.logOut,name='logout'),
    path("login/otp",views.email_otp_login,name='login_otp',),
    path("logi/otp/verify",views.verify_otp,name='verify_otp'),
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name="accounts/password_reset.html",
            email_template_name="accounts/password_reset_email.html",
            subject_template_name="accounts/password_reset_subject.txt",
            success_url=reverse_lazy("accounts:password_reset_done"),
            from_email=None,


        ),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='accounts/password_reset_done.html',
        ),
        name="password_reset_done"
    ),
    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/password_reset_confirm.html",
             success_url="/accounts/reset/done/",

        ),
        name="password_reset_confirm"
    ),
    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name="accounts/password_reset_complete.html"
        ),
        name="password_reset_complete"
    )
]
