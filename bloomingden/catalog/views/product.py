from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Prefetch

from ..models import Product, Category


def product_list(request):
    products = (
        Product.objects
        .filter(status="active")
        .select_related("category", "seller")
    )

    q = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()
    sort = request.GET.get("sort", "").strip()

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

    categories = Category.objects.filter(
        is_active=True
    ).select_related("parent").order_by("sort_order", "name")

    return render(
        request,
        "catalog/products.html",
        {
            "category_sections": category_sections,
            "product_count": product_count,
            "categories": categories,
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
