from django.db import models
from django_resized import ResizedImageField

class CrudTest(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    active = models.BooleanField(default=True)
    image = ResizedImageField(size=[600,600], quality=85 ,upload_to='images/', blank=True)

    def __str__(self):
        return self.name