from django.db import models

class Photos(models.Model):

    photo = models.ImageField(upload_to="photos")

    def __str__(self):
        return self.photo
