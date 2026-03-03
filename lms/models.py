from django.db import models

# Create your models here.

class Teacher(models.Model):
    first_name = models.CharField(verbose_name="Ismi" ,max_length=100)
    last_name = models.CharField(verbose_name='familiyasi',max_length=100)
    # phone_number = models.CharField(verbose_name='telefon raqam (+998...)',max_length=100)
    # staj = models.IntegerField()

    class Meta:
        verbose_name = "O'qituvchi"
        verbose_name_plural = "O'qituvchilar"
        ordering = ['last_name','first_name']

    def __str__(self):
        full_name=self.first_name+' '+self.last_name
        return full_name


class Student(models.Model):
    name = models.CharField(verbose_name='f.i.o',max_length=100)
    age = models.IntegerField()
    course = models.IntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        verbose_name = "O'quvchi"
        verbose_name_plural = "O'quvchilar"
        ordering = ['name','age']

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(verbose_name='fan',max_length=100)

    def __str__(self):
        return self.name


class SubjectTeacher(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True, blank=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)


class Marks(models.Model):
    name = models.CharField(verbose_name='baho',max_length=100)
    balloon = models.IntegerField()
    description = models.CharField(verbose_name='description',max_length=100)
    student = models.ForeignKey(Student, on_delete=models.SET_NULL, null=True, blank=True)
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name