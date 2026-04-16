from django import forms
from .models import Cigarette

class CigaretteForm(forms.ModelForm):
    """香烟表单"""
    class Meta:
        model = Cigarette
        fields = ['name', 'brand', 'purchase_price', 'sale_price',
                 'stock', 'specification', 'notes']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入香烟名称'}),
            'brand': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入品牌'}),
            'purchase_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'sale_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0'}),
            'specification': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '可选备注信息'}),
        }

    def clean_sale_price(self):
        """验证售价不能低于进价"""
        purchase_price = self.cleaned_data.get('purchase_price')
        sale_price = self.cleaned_data.get('sale_price')

        if sale_price < purchase_price:
            raise forms.ValidationError('售价不能低于进价')
        return sale_price