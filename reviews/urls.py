from django.urls import path
from . import views


urlpatterns = [
    path('submit/',views.CodeSubmissionView.as_view(),name='submit_code'),
    path('submission/<int:pk>/',views.CodeSubmissionDetailView.as_view(),name='submission_detail'),
]