from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Category, News


class NewsVisibilityTests(TestCase):
    def setUp(self):
        self.category, _ = Category.objects.get_or_create(name='Қазақстан футболы', slug='qazaqstan-futboly')

    def test_draft_is_not_visible_on_home(self):
        News.objects.create(title='Draft', slug='draft', content='text', author='Admin', category=self.category)
        response = self.client.get(reverse('news:home'))
        self.assertNotContains(response, 'Draft')

    def test_published_news_is_visible(self):
        article = News.objects.create(title='Published', slug='published', content='text', author='Admin', category=self.category, is_published=True, published_at=timezone.now())
        response = self.client.get(reverse('news:detail', kwargs={'slug': article.slug}))
        self.assertContains(response, 'Published')

    def test_unicode_slug_detail_url_works(self):
        article = News.objects.create(title='Кирилл', slug='ываваыва', content='text', author='Admin', category=self.category, is_published=True, published_at=timezone.now())
        response = self.client.get(reverse('news:detail', kwargs={'slug': article.slug}))
        self.assertContains(response, 'Кирилл')

    def test_filtered_news_is_not_rendered_twice(self):
        for index in range(4):
            News.objects.create(title=f'Match {index}', slug=f'match-{index}', content='news', author='Admin', category=self.category, is_published=True, published_at=timezone.now())
        response = self.client.get(reverse('news:home'), {'category': self.category.slug})
        self.assertEqual(response.content.count(b'Match 0'), 1)

    def test_admin_requires_authentication(self):
        response = self.client.get(reverse('admin:news_news_add'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login/', response['Location'])

    def test_published_news_image_url_is_rendered(self):
        article = News.objects.create(title='Photo news', slug='photo-news', content='text', author='Admin', category=self.category, image='news/photo.jpg', is_published=True, published_at=timezone.now())
        response = self.client.get(article.get_absolute_url())
        self.assertContains(response, '/media/news/photo.jpg')

    def test_search_and_category_filter(self):
        News.objects.create(title='Астана футболы', slug='astana', content='news', author='Admin', category=self.category, is_published=True, published_at=timezone.now())
        response = self.client.get(reverse('news:home'), {'q': 'Астана', 'category': self.category.slug})
        self.assertContains(response, 'Астана футболы')
