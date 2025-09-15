from django.db import models
from django.urls import reverse
# Create your models here.
class Company(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    address=models.TextField()
    city=models.CharField(max_length=50)
    def __str__(self):
        return self.name
    def get_absolute_url(self):
        return reverse('details',kwargs={'pk':self.pk})
