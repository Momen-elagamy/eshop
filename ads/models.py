from django.db import models

class Ad(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to="ads/")
    link = models.URLField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    clicks = models.PositiveIntegerField(default=0)  # عدد النقرات

    def __str__(self):
        return self.title
