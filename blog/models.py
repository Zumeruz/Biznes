from django.db import models


class Malumot1(models.Model):
    name=models.CharField(max_length=50)
    text=models.TextField()
    img=models.ImageField()
    def __str__(self):
        return self.name

class Tekin(models.Model):
    name=models.CharField(max_length=50)
    text=models.TextField()
    img=models.ImageField()
    def __str__(self):
        return self.name

class Taklif(models.Model):
    name=models.CharField(max_length=50)
    text=models.TextField()
    img=models.ImageField()
    def __str__(self):
        return self.name

class Bonus(models.Model):
    name=models.CharField(max_length=50)
    text=models.TextField()
    img=models.ImageField()
    def __str__(self):
        return self.name

class Chegirma(models.Model):
    name=models.CharField(max_length=50)
    text=models.TextField()
    img=models.ImageField()
    def __str__(self):
        return self.name