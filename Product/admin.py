from django.contrib import admin
from django import forms
from .models import Product
from cloudinary_storage.storage import MediaCloudinaryStorage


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
            storage = MediaCloudinaryStorage()
            filename = storage.save('products/' + image.name, image)
            obj.ProductImage = storage.url(filename)

        super().save_model(request, obj, form, change)


admin.site.register(Product, ProductAdmin)