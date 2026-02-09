from django.db import models

class News(models.Model):
    headline = models.CharField(max_length=255)
    body = models.TextField()
    date = models.DateField()
    
    'This part lets us see the headline as the name instead of just News object 1'
    def __str__(self):
        return self.headline
    