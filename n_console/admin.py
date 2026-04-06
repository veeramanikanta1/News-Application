from django.contrib import admin
from .models import news_app,Category,Sub_Category
class news_admin(admin.ModelAdmin):

    list_display = ('news_title','news_type', 'category')
    list_filter = ('news_title',)
    search_fields = ('news_title','news_type')
    list_display_links = ('news_title',)
    # list_editable = ('is_active',)
    # ordering = ('full_name',)
    exclude = ('sub_category','publication_status','visibility','gallery_images','video_url')

admin.site.register(news_app,news_admin)
admin.site.register(Category)
admin.site.register(Sub_Category)
# Register your models here.
