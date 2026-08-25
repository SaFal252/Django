from django.db import models

# Create your models here.
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name
    
class student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    address = models.TextField()
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE, default=None
    )

    def __str__(self):
        return self.name


    
class Book(models.Model):
    title = models.CharField(max_length=25)
    author = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=100)
    def __str__(self) :
        return self.title

class HR(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    email = models.EmailField()
    phone =models.CharField(max_length=15)
    def __str__(self):
        return self.name    