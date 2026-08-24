from django.db import models

# Create your models here.
class Item(models.Model):

    STATUS_CHOICES = [
        ('notstarted', 'Not Started'),
        ('inprogress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default = 'notstarted')

    def __str__(self):
        return f"{self.title} by {self.author}"

