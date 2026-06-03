from rest_framework import serializers
from .models import Course, Student


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    course_write = serializers.ChoiceField(choices=
                                                   Course.objects.all(),
                                                   write_only=True)


    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'address', 'mark', 'phone', 'email', 'course', 'course_write']
        depth = 1  

    


    def create(self, validated_data):
        course_write = validated_data.pop("course_write")
        student = Student.objects.create(course=course_write, **validated_data)
        student.save()
        return student

    def update(self, instance, validated_data):
        instance.course =  validated_data.pop("course_write") or instance.course
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
    
class StudentAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'  
        depth = 1