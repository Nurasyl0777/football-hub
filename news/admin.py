from django.contrib import admin
from django.utils import timezone
from .models import Category, News


admin.site.site_header = 'Django admin panel'
admin.site.site_title = 'Django admin panel'
admin.site.index_title = 'Django admin panel'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'is_published', 'published_at')
    list_filter = ('is_published', 'category', 'published_at')
    search_fields = ('title', 'content', 'author')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    list_editable = ('is_published',)
    actions = ('publish_selected', 'unpublish_selected')

    @admin.action(description='Жариялау (қазірден бастап)')
    def publish_selected(self, request, queryset):
        updated = queryset.update(is_published=True, published_at=timezone.now())
        self.message_user(request, f'{updated} жаңалық жарияланды.')

    @admin.action(description='Жариялауды тоқтату (черновикке ауыстыру)')
    def unpublish_selected(self, request, queryset):
        updated = queryset.update(is_published=False)
        self.message_user(request, f'{updated} жаңалық черновикке ауыстырылды.')
