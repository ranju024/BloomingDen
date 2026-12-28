from django.db.models import Q
from .models import Message


def cart_item_count(request):
    cart = request.session.get('cart', {})
    total_items = sum(item['quantity'] for item in cart.values())

    unread_message_count = 0

    if request.user.is_authenticated:
        unread_message_count = Message.objects.filter(
            is_read=False
        ).exclude(
            sender=request.user
        ).filter(
            Q(conversation__buyer=request.user) |
            Q(conversation__seller__user=request.user)
        ).count()

    return {
        'cart_item_count': total_items,
        'unread_message_count': unread_message_count,
    }