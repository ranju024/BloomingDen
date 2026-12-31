from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Prefetch
from django.core.cache import cache
import hashlib

from ..models import Product, Category

def product_list(request):
    q = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()
    sort = request.GET.get("sort", "").strip()

    cache_data = f"{q}:{category_slug}:{sort}"
    cache_hash = hashlib.md5(cache_data.encode()).hexdigest()
    version = cache.get("catalog_cache_version", 1)
    cache_key = f"product_list_{version}_{cache_hash}"

    def get_product_data():
        products = (
            Product.objects
            .filter(status="active")
            .select_related("category", "seller")
        )

        if q:
            products = products.filter(
                Q(name__icontains=q) |
                Q(description__icontains=q)
            )

        if category_slug:
            products = products.filter(category__slug=category_slug)

        if sort == "low":
            products = products.order_by("price", "-created_at")
        elif sort == "high":
            products = products.order_by("-price", "-created_at")
        else:
            products = products.order_by("-created_at")

        category_queryset = (
            Category.objects
            .filter(is_active=True, products__in=products)
            .distinct()
            .order_by("sort_order", "name")
            .prefetch_related(
                Prefetch(
                    "products",
                    queryset=products.prefetch_related("images"),
                    to_attr="listed_products",
                )
            )
        )

        category_sections = []
        product_count = 0

        for category in category_queryset:
            category_products = category.listed_products

            if category_products:
                category_sections.append({
                    "category": category,
                    "products": category_products,
                })
                product_count += len(category_products)

        categories = list(
            Category.objects
            .filter(is_active=True)
            .select_related("parent")
            .order_by("sort_order", "name")
        )

        return {
            "category_sections": category_sections,
            "product_count": product_count,
            "categories": categories,
        }

    data = cache.get_or_set(
        cache_key,
        get_product_data,
        timeout=300,
    )

    return render(
        request,
        "catalog/products.html",
        {
            **data,
            "search_query": q,
            "selected_category": category_slug,
            "selected_sort": sort,
        },
    )

def product_detail(request, slug):
    product = get_object_or_404(
        Product,
        slug=slug,
        status="active",
    )

    related_products = (
        Product.objects
        .filter(
            category=product.category,
            status="active",
        )
        .exclude(pk=product.pk)
        .select_related("category", "seller")
        .prefetch_related("images")[:4]
    )

    # If there are no products in this category,
    # show products from its parent category group.
    if not related_products:
        if product.category.parent_id:
            related_products = (
                Product.objects
                .filter(
                    category__parent=product.category.parent,
                    status="active",
                )
                .exclude(pk=product.pk)
            )
        else:
            related_products = (
                Product.objects
                .filter(
                    category__parent=product.category,
                    status="active",
                )
                .exclude(pk=product.pk)
            )

        related_products = (
            related_products
            .select_related("category", "seller")
            .prefetch_related("images")[:4]
        )

    return render(
        request,
        "catalog/product_detail.html",
        {
            "product": product,
            "related_products": related_products,
        },
    )
