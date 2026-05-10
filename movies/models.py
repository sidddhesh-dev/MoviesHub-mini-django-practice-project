from django.db import models

class Movies(models.Model):
    name=models.CharField(max_length=50)
    gener=models.CharField(max_length=50)
    img=models.URLField()
    description=models.TextField()
    imdb=models.FloatField()


    def __str__(self):
        return self.name

