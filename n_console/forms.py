from django import forms
from .models import news_app,Category,Sub_Category
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        widgets = {
            'category': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = Sub_Category
        fields = '__all__'
        widgets = {
            'category': forms.Select(attrs={'class':'form-control'}),
            'sub_category': forms.TextInput(attrs={'class':'form-control'})
        }
class NewsForms(forms.ModelForm):
    class Meta:
        model = news_app
        fields='__all__'
        widgets = { 'news_title': forms.TextInput(attrs={'class':'form-control'}),
                    'news_short_summary': forms.TextInput(attrs={'class': 'form-control'}),
                    'news_type': forms.TextInput(attrs={'class':'form-control'}),
                    'cover_image': forms.FileInput(attrs={'class':'form-control'}),}