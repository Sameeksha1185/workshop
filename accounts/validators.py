import os

from django.core.exceptions import ValidationError

ALLOWED_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.webp']
MAX_SIZE_MB = 2


def validate_image(image):
    """Only allow JPG, PNG or WEBP files that are at most 2 MB."""
    extension = os.path.splitext(image.name)[1].lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError('Only JPG, PNG or WEBP images are allowed.')
    if image.size > MAX_SIZE_MB * 1024 * 1024:
        raise ValidationError('Image is too large. Maximum size is %d MB.' % MAX_SIZE_MB)
