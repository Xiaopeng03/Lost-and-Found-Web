from django.db import models
from django.utils import timezone

class firstModel(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    changeTime = models.DateTimeField(auto_now=True)
    createTime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Picture(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='static/media/')
    changeTime = models.DateTimeField(auto_now=True)
    createTime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

