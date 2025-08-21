from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import Rating




@receiver(post_save,sender=Rating)

def updateRating(sender,instance,created, **kwargs):
    if created:

        article = instance.article

        article.rating_total = sum(arc.value for arc in article.ratings.all())

        article.rating_count = article.ratings.count()
        article.save()


        send_mail(
            'Thank you for rating', f'You rated "{article.headline}" with {instance.value} stars.',
            settings.DEFAULT_FROM_EMAIL,

            [instance.user.email],
            fail_silently=True
        )
