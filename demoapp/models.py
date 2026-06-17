from django.db import models

# Create your models here.
class demetable(models.Model):
    name=models.CharField(max_length=255)
    age=models.IntegerField()


class Photo(models.Model):
    name=models.CharField(max_length=255,null=True)
    price=models.IntegerField(null=True)
    
    image = models.ImageField(upload_to='photos/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

class addtocard(models.Model):
    cid=models.IntegerField()
    name=models.CharField(max_length=255,null=True)
    price=models.IntegerField(null=True)
    