from django.db import models

from asset.enums import CategoryAsset, StatusAsset


# Create your models here.
class AssetModel(models.Model):
    name = models.CharField()
    buy_date = models.DateField()
    sell_date = models.DateField(null=True, blank=True)
    buy_price = models.DecimalField(max_digits=12, decimal_places=2)
    sell_price = models.DecimalField(max_digits=12, decimal_places=2, null=True)
    category = models.CharField(choices=[(c.value, c.name) for c in CategoryAsset], default=CategoryAsset.FOOD.value)
    status = models.CharField(choices=[(c.value, c.name) for c in StatusAsset], default=StatusAsset.USING.value)
    expired_date = models.DateField(null=True, blank=True)
    reason = models.CharField(null=True)
    note = models.CharField(null=True)