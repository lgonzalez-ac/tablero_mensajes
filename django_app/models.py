from django.db import models

# Create your models here.
class Post(models.Model):
    text = models.TextField()
    
    def __str__(self):
        return self.text[:50]  # Return first 50 characters of the post
    
    
class producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)   

 