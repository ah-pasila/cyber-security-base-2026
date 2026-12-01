from django.db import models
#from django.contrib.auth.models import User

# Create your models here.

class Route(models.Model):
#    runner = models.ForeignKey(User, on_delete=models.CASCADE)
    route_name = models.CharField(max_length=100)
    route_description =  models.CharField(max_length=200)
    route_length = models.IntegerField(default=0)