from django import template
from ..models import Review

register = template.Library()

@register.filter(name='has_reviewed')
def has_reviewed(user, destination_id):
    """Return True if the given user has already reviewed the destination (by id).

    Usage in template: {% if not user|has_reviewed:destination.pk %}
    """
    try:
        if not user or not user.is_authenticated:
            return False
        return Review.objects.filter(user=user, destination_id=destination_id).exists()
    except Exception:
        # On any unexpected error, return False to avoid breaking the template
        return False
