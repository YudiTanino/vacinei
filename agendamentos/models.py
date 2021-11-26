from django.db import models
from django.conf import settings

class 

class Agendamento(models.Model):
    name = models.CharField(max_length=255)
    ingredients = models.TextField(max_length=2047)
    preparation = models.TextField(max_length=2047)
    poster_url = models.URLField(max_length=200, null=True)
    date = models.DateTimeField(auto_now_add=True)
    last_edit = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name}'