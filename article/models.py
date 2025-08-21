from django.db import models

# Create your models here.
from django.core.mail import send_mail
from django.conf import settings
from users.models import CustomUser
from django.db.models.signals import post_save
from django.dispatch import receiver

class Article(models.Model):

    Category_Choices = (
        ('latest', 'Latest'),
        ('politics', 'Politics'),
         ('entertainment', 'Entertainment'),
        
        ('opinion', 'Opinion'),

        ('business', 'Business'),
        ('jobs', 'Jobs'),
        ('sports', 'Sports'),

       
        ('crime', 'Crime'),
        ('tech', 'Tech'),
    )


    
    headline = models.CharField(max_length=500)
    body = models.TextField()
    
    rating_total = models.IntegerField(default=0)
    rating_count = models.IntegerField(default=0)
    publishing_time = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=50, choices=Category_Choices, default='latest')


    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='articles')




    def average_rating(self):

        if self.rating_count==0:

            return 0
        

        return round(self.rating_total/self.rating_count, 2)

    def __str__(self):
        return self.headline
    




class Rating(models.Model):

    Rating_choices = [(0,0),(1,1),(2,2),(3,3), (4, 4)]
    article = models.ForeignKey(Article,on_delete=models.CASCADE, related_name='ratings')
    created_at = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE)
    
    value = models.IntegerField(choices=Rating_choices)

    class Meta:


        unique_together = ( 'user','article')
