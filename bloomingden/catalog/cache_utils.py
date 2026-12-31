from django.core.cache import cache

#deletes the homepage cache and increments a version number 
# for product listings.
def invalidate_catalog_cache():
    cache.delete("homepage_collections")

    if not cache.add("catalog_cache_version", 1, timeout=None):
        cache.incr("catalog_cache_version")