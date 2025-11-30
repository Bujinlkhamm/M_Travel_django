from django import template

register = template.Library()

@register.filter
def has_reviewed(user, destination):
    """
    Returns True if the user has already reviewed the destination.
    Replace this logic with your actual review checking code.
    """
    if not user.is_authenticated:
        return False
    # Example: assuming a Review model with user and destination fields
    return destination.reviews.filter(user=user).exists()
