from django.urls import path
from .views import CourseAPIView, CourseRetrieveAPIView, StudentAPIView, StudentRetrieveAPIView, CourseStudentsAPIView

urlpatterns = [
    path('courses/', CourseAPIView.as_view()),
    path('courses/<int:pk>/', CourseRetrieveAPIView.as_view()),
    path('courses/<int:course_id>/students/', CourseStudentsAPIView.as_view()), 

    path('students/', StudentAPIView.as_view()),
    path('students/mark/<int:mark_id>/', StudentAPIView.as_view()),

    path('students/<int:pk>/', StudentRetrieveAPIView.as_view()),
]