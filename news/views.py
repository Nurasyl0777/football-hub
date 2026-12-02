from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, News


CATEGORY_PRESENTATIONS = {
    'europa-futboly': {'theme': 'europe', 'icon': '✦', 'short': 'Еуропаның үздік чемпионаттары мен клубтарынан соңғы жаңалықтар.', 'description': 'Еуропа алаңдарындағы ең маңызды матчтар, клубтар және футбол жұлдыздары туралы.'},
    'chempiondar-ligasy': {'theme': 'champions', 'icon': '★', 'short': 'Еуропаның басты клубтық турниріндегі тартыс пен нәтижелер.', 'description': 'Чемпиондар лигасының ойындары, плей-офф кезеңі және турнир жаңалықтары.'},
    'qazaqstan-futboly': {'theme': 'kazakhstan', 'icon': '◆', 'short': 'Қазақстан Премьер-лигасы мен ұлттық футболдағы оқиғалар.', 'description': 'Қазақстан клубтары, ұлттық құрама және отандық футболдың дамуы туралы.'},
    'transferler': {'theme': 'transfers', 'icon': '↔', 'short': 'Ойыншылар ауысымы, келісімшарттар және нарықтағы жаңа қозғалыстар.', 'description': 'Трансфер нарығындағы ресми келісімдер мен расталған жаңалықтар.'},
}


def published_news():
    return News.objects.filter(is_published=True, published_at__lte=timezone.now()).select_related('category')


def home(request):
    queryset = published_news()
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    if query:
        queryset = queryset.filter(Q(title__icontains=query) | Q(content__icontains=query) | Q(author__icontains=query))
    if category_slug:
        queryset = queryset.filter(category__slug=category_slug)
    selected_category = Category.objects.filter(slug=category_slug).first() if category_slug else None
    default_card = {'theme': 'default', 'icon': '⚽', 'short': 'Футбол әлеміндегі жаңалықтар.', 'description': ''}
    category_cards = [
        {'category': category, **CATEGORY_PRESENTATIONS.get(category.slug, default_card)}
        for category in Category.objects.all()
    ]
    context = {
        'featured_news': list(queryset[:3]),
        'latest_news': queryset[3:],
        'categories': Category.objects.all(),
        'active_category': category_slug,
        'query': query,
        'selected_category': selected_category,
        'category_info': CATEGORY_PRESENTATIONS.get(category_slug),
        'category_cards': category_cards,
    }
    return render(request, 'news/home.html', context)


def detail(request, slug):
    article = get_object_or_404(published_news(), slug=slug)
    return render(request, 'news/detail.html', {'article': article})

# Create your views here.
