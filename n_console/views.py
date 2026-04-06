from django.contrib.auth.decorators import login_required
from . models import news_app,Category,Sub_Category
from .forms import NewsForms
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
import json
from datetime import datetime
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

def show_all_news(request):
    newses = news_app.objects.all()
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(newses, 2)  # Setting total number of products in a page : 3

    try:
        newses = paginator.page(page_num)  #
    except PageNotAnInteger:
        newses = paginator.page(1)
    except EmptyPage:
        newses = paginator.page(paginator.num_pages)
    context = {
        'newses':newses
    }
    return render(request,'showall.html',context)
def news_detail(request,pk):
    news = news_app.objects.get(id=pk)
    context = {
        'news':news
    }
    return render(request,'news_details.html',context)

def add_news(request):
    form=NewsForms()
    if request.method=='POST':
        form=NewsForms(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('show_all_news')
    return render(request,'add_forms.html',{'form':form})

def update_news(request,pk):
    doctor = news_app.objects.get(id=pk)
    form=NewsForms(instance=doctor)
    if request.method=='POST':
        form=NewsForms(request.POST,request.FILES,instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('show_all_news')
    return render(request,'update_details.html',{'form':form})

def delete_news(request,pk):
    doctor = news_app.objects.get(id=pk)
    doctor.delete()
    return redirect('show_all_news')

def newsList(request):
    news_list = news_app.objects.all().order_by('-publish_date')
    categories = Category.objects.all()
    subcategories = Sub_Category.objects.all()
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(news_list, 2)  # Setting total number of products in a page : 3

    try:
        news_list = paginator.page(page_num)  #
    except PageNotAnInteger:
        news_list = paginator.page(1)
    except EmptyPage:
        news_list = paginator.page(paginator.num_pages)
    # Latest first
    return render(request, 'news_list.html', {'news_list': news_list,'categories': categories,
        'subcategories': subcategories,})

@login_required(login_url='accounts/login')
def newsDelete(request, id):
    news = get_object_or_404(news_app, id=id)
    if request.method == "POST":
        news.delete()
        messages.success(request, 'News deleted successfully!')
        return redirect('newsList')
    return redirect('newsList')

@login_required(login_url='accounts/login')
def EditNews(request, pk):
    news = get_object_or_404(news_app, id=pk)
    if request.method == 'POST':
        news.news_title = request.POST.get('news_title')
        news.news_short_summary = request.POST.get('news_short_summary')
        news.news_full_description = request.POST.get('news_full_description')
        news.news_type = request.POST.get('news_type')
        # news.category = request.POST.get('category')
        # news.sub_category = request.POST.get('sub_category')
        news.category_id = request.POST.get('category')
        news.sub_category_id = request.POST.get('sub_category')
        news.publish_date = request.POST.get('publish_date')
        news.publish_time = request.POST.get('publish_time')
        news.expiry_date = request.POST.get('expiry_date') or None
        news.publication_status = request.POST.get('publication_status')
        news.visibility = request.POST.get('visibility')
        news.featured_news = request.POST.get('featured_news') == 'True'
        news.priority_order = request.POST.get('priority_order') or 0
        news.image_caption = request.POST.get('image_caption')
        news.image_alt_text = request.POST.get('image_alt_text')
        news.video_url = request.POST.get('video_url')
        if 'cover_image' in request.FILES:
            news.cover_image = request.FILES['cover_image']
        if 'gallery_images' in request.FILES:
            news.gallery_images = request.FILES['gallery_images']
        if 'document_attachments' in request.FILES:
            news.document_attachments = request.FILES['document_attachments']
        try:
            news.save()
            messages.success(request, 'News updated successfully!')
        except Exception as e:
            messages.error(request, f'Error updating news: {str(e)}')
    return redirect('newsList')

@login_required(login_url='accounts/login')
def newsDetailsJson(request, pk):
    news = get_object_or_404(news_app, id=pk)
    publish_date = news.publish_date.strftime('%Y-%m-%d') if news.publish_date else ''
    publish_time = news.publish_time.strftime('%H:%M:%S') if news.publish_time else ''
    expiry_date = news.expiry_date.strftime('%Y-%m-%d') if news.expiry_date else ''
    data = {
        'id': news.id,
        'news_title': news.news_title,
        'news_short_summary': news.news_short_summary,
        'news_full_description': news.news_full_description,
        'news_type': news.news_type,
         'category': news.category.category if news.category else '',
        'sub_category': news.sub_category.sub_category if news.sub_category else '',
        'publish_date': publish_date,
        'publish_time': publish_time,
        'expiry_date': expiry_date,
        'publication_status': news.publication_status,
        'visibility': news.visibility,
        'featured_news': news.featured_news,
        'priority_order': news.priority_order,
        'cover_image': news.cover_image.url if news.cover_image else '',
        'image_caption': news.image_caption,
        'image_alt_text': news.image_alt_text,
        'gallery_images': news.gallery_images if news.gallery_images else '',
        'video_url': news.video_url,
        'document_attachments': news.document_attachments.url if news.document_attachments else '',
    }
    return JsonResponse(data)

@login_required(login_url='accounts/login')
def add_news1(request):
    if request.method == 'POST':
        try:
            news = news_app()
            news.news_title = request.POST.get('news_title')
            news.news_short_summary = request.POST.get('news_short_summary')
            news.news_full_description = request.POST.get('news_full_description')
            news.news_type = request.POST.get('news_type')
            news.category_id = request.POST.get('category')
            news.sub_category_id = request.POST.get('sub_category')
            publish_date = request.POST.get('publish_date')
            if publish_date:
                news.publish_date = datetime.strptime(publish_date, '%Y-%m-%d').date()
            publish_time = request.POST.get('publish_time')
            if publish_time:
                news.publish_time = datetime.strptime(publish_time, '%H:%M').time()
            expiry_date = request.POST.get('expiry_date')
            if expiry_date:
                news.expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
            news.publication_status = request.POST.get('publication_status')
            news.visibility = request.POST.get('visibility')
            news.featured_news = request.POST.get('featured_news') == 'True'
            priority = request.POST.get('priority_order')
            news.priority_order = int(priority) if priority else None
            if 'cover_image' in request.FILES:
                news.cover_image = request.FILES['cover_image']

            news.image_caption = request.POST.get('image_caption')
            news.image_alt_text = request.POST.get('image_alt_text')

            # Gallery Images (JSON)
            gallery = request.POST.get('gallery_images')
            if gallery:
                try:
                    news.gallery_images = json.loads(gallery)
                except:
                    news.gallery_images = gallery
            news.video_url = request.POST.get('video_url')
            if 'document_attachments' in request.FILES:
                news.document_attachments = request.FILES['document_attachments']
            news.save()
            messages.success(request, 'News added successfully!')
            return redirect('newsList')  # Change to your news list URL name
        except Exception as e:
            messages.error(request, f'Error adding news: {str(e)}')
            return redirect('newsList')
    news_list = news_app.objects.all().order_by('-publish_date')
    return render(request, 'news_list.html', {'news_list': news_list})

@login_required(login_url='accounts/login')
def searchBar(request):
    if request.method == 'GET':  # get = Get => True
        query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
        if query:  # True
            newapp = news_app.objects.filter(news_title__icontains=query)  # 999 = 4 records found
            return render(request, 'searchbar.html', {"newapp": newapp})
        else:
            print("No Products Found to show in the Database")
            return render(request, 'searchbar.html', {})