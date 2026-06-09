from django.db import models

class IngredientTypes(models.Model): # Parent Groupinf for Ingrients, Fruit, Bakery, etc
    ingredientTypes_id = models.AutoField(primary_key=True)
    ingredientTypes_name = models.CharField(max_length=255, null=True)
    ingredientTypes_active = models.BooleanField(default=True)


class Ingredients(models.Model): # Individual ingredients, Apple, Chicken, Salt, etc
    ingredients_id = models.AutoField(primary_key=True)
    ingredients_name = models.CharField(max_length=255, null=True)
    ingredients_type = models.ForeignKey("meals.IngredientTypes", null=True, blank=True, on_delete=models.SET_NULL)
    ingredientactive = models.BooleanField(default=True)