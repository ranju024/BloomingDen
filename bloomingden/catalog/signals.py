from django.db import transaction
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Product, ProductImage
from .cache_utils import invalidate_catalog_cache

@receiver([post_save, post_delete], sender=Product)
def product_changed(sender, instance, **kwargs):
    transaction.on_commit(invalidate_catalog_cache)

@receiver([post_save, post_delete], sender=ProductImage)
def product_image_changed(sender, instance, **kwargs):
    transaction.on_commit(invalidate_catalog_cache)