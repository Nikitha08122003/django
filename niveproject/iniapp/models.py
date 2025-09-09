from django.db import models

# Create your models here.

class information(models.Model):
    name=models.CharField(max_length=78)
    age=models.IntegerField()
    date=models.DateField()
    mssg=models.TextField()

    def __str__(self):
        return self.name