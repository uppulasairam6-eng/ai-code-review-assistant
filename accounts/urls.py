from django.urls import path
from . import views


urlpatterns = [
    path('register/',views.RegisterView.as_view(),name='register'),
    path('login/',views.LoginView.as_view(),name='login'),
    path('dashboard/',views.DashboardView.as_view(),name='dashboard'),
    path('logout/',views.LogoutView.as_view(),name='logout'),
    path('submission/<int:pk>/',views.CodeSubmissionDetailView.as_view(),name='submission_detail'),
    path('review_history/',views.ReviewHistoryView.as_view(),name='review_history'),
]
