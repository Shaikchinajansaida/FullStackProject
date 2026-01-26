from django.db import models
from django.contrib.auth.models import User


class PG(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    area = models.CharField(max_length=100)
    rent = models.IntegerField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    contact = models.CharField(max_length=15)

    def avg_rating(self):
        reviews = self.review_set.all()
        if reviews.exists():
            return round(sum([r.food_rating for r in reviews]) / reviews.count(), 1)
        return 0


    def __str__(self):
        return self.name

class Menu(models.Model):
    pg = models.ForeignKey(PG, on_delete=models.CASCADE)
    date = models.DateField(auto_now=True)
    breakfast = models.CharField(max_length=200)
    lunch = models.CharField(max_length=200)
    dinner = models.CharField(max_length=200)

class Review(models.Model):
    pg = models.ForeignKey(PG, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food_rating = models.IntegerField()
    hygiene_rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Complaint(models.Model):
    STATUS = (
('Pending', 'Pending'),
('Resolved', 'Resolved')
)
    pg = models.ForeignKey(PG, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)