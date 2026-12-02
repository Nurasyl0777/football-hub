from .models import Category


def navigation(request):
    return {'nav_categories': Category.objects.all()}
