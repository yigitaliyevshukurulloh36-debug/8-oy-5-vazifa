from rest_framework import status
from rest_framework.generics import get_object_or_404, ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView

from .srializers import CourseSerializer, StudentSerializer, StudentAdminSerializer
from .models import Course, Student
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated

class StudentAPIView(ListCreateAPIView):
    queryset = Student.objects.all()
    
    def get_serializer_class(self):
        if self.request.user and self.request.user.is_staff: 
            return StudentAdminSerializer
        return StudentSerializer  
    
    def get_queryset(self):
        queryset = Student.objects.all()
        mark = self.request.query_params.get('mark')
        if mark:
            queryset = queryset.filter(mark=mark)
        return queryset


class StudentRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    
    def get_serializer_class(self):
        if self.request.user and self.request.user.is_staff:
            return StudentAdminSerializer
        return StudentSerializer

class CourseAPIView(ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class CourseRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer



class CourseStudentsAPIView(ListAPIView):
    serializer_class = StudentSerializer
    
    def get_queryset(self):
        course_id = self.kwargs.get('course_id')
        return Student.objects.filter(course_id=course_id)
    
    def get_serializer_class(self):
        if self.request.user and self.request.user.is_staff:
            return StudentAdminSerializer
        return StudentSerializer