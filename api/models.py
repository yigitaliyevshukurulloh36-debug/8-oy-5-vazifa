from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class Course(models.Model):
    name = models.CharField(max_length=255, verbose_name='Kurs nomi')
    price = models.DecimalField(max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0, message="Narxni 0 dan katta kiritishingiz kerak !!!")],
                                verbose_name="Narx")
    duration = models.IntegerField(validators=[MinValueValidator(0, message="0 dan katta raqam kiriting")],
                                   verbose_name="Davomiyligi")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"


class Student(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    age = models.IntegerField(validators=[MinValueValidator(7, message="Yoshi 7 dan  oshganlar uchun !!!"),
                                          MaxValueValidator(50, message="50 yoshgacha olinadi !!!")],
                              verbose_name="Yosh")
    image = models.ImageField(upload_to='Students_image/', null=True, blank=True, verbose_name="Rasmi")
    address = models.CharField(max_length=255, verbose_name='Manzil 📍')
    mark = models.IntegerField(validators=[
        MinValueValidator(0 , message="Eng kichik ball 0 yoki undan katta bo'lishi kerak "),
        MaxValueValidator(100, message="Eng yuqori ball 100 gavha bo'lishi kerak ")
    ], verbose_name="Baho")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="students", verbose_name="Kursi")
    phone = PhoneNumberField(region='UZ', unique=True, help_text="Namuna: +998901234567", error_messages={
        'invalid': "Iltimos raqamni namunadagidek kiriting !!!",
        'null': "Raqam kiritish shart !!! ",
        'unique': "Bu raqam orqali LOGIN mavjud !!!",
    }, verbose_name="TEL ☎️")
    email = models.EmailField(max_length=255, unique=True, null=True, help_text='Namuna misol@gmail.com',
                              error_messages={
                                  'invalid': "Iltimos raqamni namunadagidek kiriting !!!",
                                  'unique': "Bu raqam orqali LOGIN qilingan !!!",
                              }, verbose_name="Email 📧")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Talaba"
        verbose_name_plural = "Talabalar"
