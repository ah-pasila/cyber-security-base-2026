from django.db import models
from django.contrib.auth.models import User
#from encrypted_field import EncryptedField

# Create your models here.https://github.com/microsoft/pylance-release/blob/main/docs/diagnostics/reportMissingImports.md

class Route(models.Model):
    creator_id = models.ForeignKey(User, on_delete=models.CASCADE)
    routename = models.CharField(max_length=100)
    routedescription =  models.CharField(max_length=200)
    routelength = models.IntegerField(default=0)

#class User(models.Model):
#    email = EncryptedField()