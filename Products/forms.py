from django import forms
from .models import Category, Product, Image


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name"].widget.attrs.update({"class": "form-control"})


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "categories", "description", "quantity", "slug"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs["class"] = "form-control"
        self.fields["description"].widget.attrs.update({"rows": 4})
        self.fields["slug"].required = False


class ImageForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = ["img"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["img"].widget.attrs.update({
            "class": "form-control",
            "accept": "image/*"
        })