from django.urls import path
from . import views


urlpatterns = [
    path('submit/',views.CodeSubmissionView.as_view(),name='submit_code')
]