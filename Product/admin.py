from django.contrib import admin
from django import forms
from .models import Product
from django.core.files.storage import default_storage


class ProductAdminForm(forms.ModelForm):
    ImageFile = forms.ImageField(required=False)

    class Meta:
        model = Product
        fields = '__all__'


class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm

    def save_model(self, request, obj, form, change):
        image = form.cleaned_data.get('ImageFile')

        if image:
            filename = default_storage.save('products/' + image.name, image)
            obj.ProductImage = default_storage.url(filename)

        super().save_model(request, obj, form, change)


admin.site.register(Product, ProductAdmin)