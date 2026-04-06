from django.db import models
from datetime import datetime
class Category(models.Model):
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.category
class Sub_Category(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='subcategories')
    sub_category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.sub_category

class news_app(models.Model):
      news_title = models.CharField(max_length=255,null=True, blank=True)
      news_short_summary = models.CharField(max_length=500,null=True, blank=True)
      news_full_description = models.TextField(null=True, blank=True)
      news_type = models.CharField(max_length=50,choices=[('Announcement', 'Announcement'),('Update', 'Update'),('Alert', 'Alert'),('Event', 'Event'),('Press Release', 'Press Release')])
      category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
      sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE, null=True, blank=True)
      publish_date = models.DateField(null=True, blank=True)
      publish_time = models.TimeField(null=True, blank=True)
      expiry_date = models.DateField(null=True, blank=True)
      publication_status = models.CharField(max_length=20,choices=[('Draft', 'Draft'),('Scheduled', 'Scheduled'),('Published', 'Published'),('Archived', 'Archived')])
      visibility = models.CharField(max_length=30,choices=[('Public', 'Public'),('Registered Users', 'Registered Users'),('Internal', 'Internal')])
      featured_news = models.BooleanField(default=False)
      priority_order = models.IntegerField(null=True, blank=True)
      # cover_image = models.ImageField(upload_to='static/images/')
      cover_image = models.ImageField(null=True, blank=True)
      image_caption = models.CharField(max_length=255,null=True, blank=True)
      image_alt_text = models.CharField(max_length=255,null=True, blank=True)
      gallery_images = models.JSONField(null=True,blank=True)
      video_url = models.URLField(null=True, blank=True)
      document_attachments = models.FileField(upload_to='news/documents/',null=True,blank=True)
    
def __str__(self):
   return self.news_title
