from django.db import models
from django.contrib.auth.models import User

# Create your models 
class Post(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    title=models.CharField(max_length=100)
    content = models.TextField(null=True, blank=True)    
    image=models.ImageField(upload_to='post_image',null=True,blank=True)