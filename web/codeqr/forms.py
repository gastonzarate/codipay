from django.conf import settings
from django.forms import ModelForm
from django import forms

from codeqr.models import Commerce,CouponPromotion,Promotion, ClientPromotion


class CommerceForm(ModelForm):
    class Meta:
        model = Commerce
        fields = ['name_commerce','city','description_commerce']
        widgets = {
             'name_commerce': forms.TextInput(attrs={'placeholder':'Nike', 'required': True,
                                             'class': 'form-control'}),
             'city': forms.TextInput(attrs={'placeholder':'New York', 'required': True, 'class':'form-control'}),
             'description_commerce': forms.TextInput(attrs={'class':'form-control','placeholder':'Just do it', 'required': True}),
         }


class PromotionForm(ModelForm):
    class Meta:
        model = Promotion
        fields = ['promotion','description_promotion','background','logo','commerce','date_finish','max_coupons',
                  'terms_and_conditions', 'hashtag_twitter','limit_for_person']
        widgets = {
             'promotion': forms.TextInput(attrs={'placeholder':'25% en pinturas para el hogar', 'required': True,
                                             'class': 'form-control', 'maxlength': '60'}),
             'description_promotion': forms.TextInput(attrs={'placeholder':'Describe tu oferta', 'required': True, 'class':'form-control','autocomplete':'off', 'maxlength': '90'}),
             'commerce': forms.Select(attrs={'class':'form-control m-b'}),
             'date_finish': forms.DateInput(attrs={'class': 'form-control', 'type':'text','data-mask':"99/99/9999"}),
             'max_coupons': forms.TextInput(attrs={'placeholder': '50', 'class': 'form-control','type':'number' , 'maxlength': '9', 'min':'0'}),
             'limit_for_person': forms.TextInput(attrs={'placeholder': '3','class': 'form-control','type':'number', 'maxlength': '9', 'min':'0'}),
             'terms_and_conditions': forms.Textarea(attrs={'class':'form-control', 'maxlength': '5000'}),
             'hashtag_twitter': forms.TextInput(
                attrs={'placeholder': 'Ingresa aqui tu Hashtag. Por defecto es #TuComercio.', 'class': 'form-control', 'maxlength': '25',
                       'pattern' : '|^[a-zA-ZñÑ]*$|', 'title':'Ingrese solo caracteres permitidos'}),

        }

    def __init__(self, user=None, **kwargs):
        super(PromotionForm, self).__init__(**kwargs)
        if user:
            self.fields['commerce'].queryset = Commerce.objects.filter(user=user)

class CouponPromotiontForm(ModelForm):
    class Meta:
        model = ClientPromotion
        fields = ['email','name']
        widgets = {
            'email': forms.TextInput(attrs={'placeholder': 'Email', 'required': True,
                       'class': 'form-control', 'type': 'email'}),
            'name': forms.TextInput(
                attrs={'placeholder': 'Nombre', 'required': True, 'class': 'form-control'}),
        }

class PromotionCouponCheckForm(forms.Form):
    commerce = forms.ModelChoiceField(queryset=Commerce.objects.all(),widget=forms.Select(attrs={
        'class':'form-control m-b'}))
    promotion = forms.ModelChoiceField(queryset=Promotion.objects.all(),widget=forms.Select(attrs={
        'class':'form-control m-b'}))
    code = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Código de Oferta'}))

    def __init__(self, user=None,*args, **kwargs):
        super(PromotionCouponCheckForm,self).__init__(*args,**kwargs)
        self.fields['promotion'].choices = Promotion.objects.none()
        if user:
            self.fields['commerce'].queryset = Commerce.objects.filter(user=user)
