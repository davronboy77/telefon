from django.db import models

class Phone(models.Model):
    rasm = models.ImageField(upload_to="phone/image")
    modeli = models.CharField(max_length=100)
    xotirasi = models.CharField(max_length=50)
    rangi = models.CharField(max_length=50)
    narxi = models.IntegerField()
    retinggi = models.FloatField()
    kament = models.TextField()
    def __str__(self):
        return self.modeli