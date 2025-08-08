from django.db import models


class Food(models.Model):
    name = models.CharField(max_length=100)
    barcode = models.CharField(max_length=50, blank=True, null=True)
    calories = models.FloatField()
    ingredients = models.TextField()
    allergens = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='foods/', blank=True, null=True)

    # AI 예측 정보
    predicted_calories = models.FloatField(blank=True, null=True)
    predicted_nutrients = models.JSONField(blank=True, null=True)

    def __str__(self):
        return self.name
