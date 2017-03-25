from django.forms import ModelForm
from django import forms

from share.models import UserShare,Offer, ClientOffer


class UserShareForm(ModelForm):
    class Meta:
        model = UserShare
        fields = ['name','facebook_page','twitter_page','youtube_channel','address','logo']
        widgets = {
             'name': forms.TextInput(attrs={'placeholder':'Nike', 'required': True,
                                             'class': 'form-control'}),
             'facebook_page': forms.TextInput(attrs={'class':'form-control'}),
             'twitter_page': forms.TextInput(attrs={'class': 'form-control'}),
             'youtube_channel': forms.TextInput(attrs={'class': 'form-control'}),
             'address': forms.TextInput(attrs={'class':'form-control'}),
         }


class OfferForm(ModelForm):
    class Meta:
        model = Offer
        fields = ['name','description','social_networks','date_finish','background','user_share','max_coupons',
                  'terms_and_conditions', 'hashtag_twitter','check_email','enter_data','limit_for_person','color_button']
        widgets = {
             'name': forms.TextInput(attrs={'placeholder':'25% en pinturas para el hogar', 'required': True,
                                             'class': 'form-control', 'maxlength': '60'}),
             'description': forms.TextInput(attrs={'placeholder':'Describe tu oferta', 'required': True, 'class':'form-control','autocomplete':'off', 'maxlength': '90'}),
             'user_share': forms.Select(attrs={'class':'form-control m-b'}),
             'date_finish': forms.DateInput(attrs={'class': 'form-control', 'type':'text','data-mask':"99/99/9999"}),
             'max_coupons': forms.TextInput(attrs={'placeholder': '50', 'class': 'form-control','type':'number' , 'maxlength': '9', 'min':'0'}),
             'limit_for_person': forms.TextInput(attrs={'placeholder': '3','class': 'form-control','type':'number', 'maxlength': '9', 'min':'0'}),
             'terms_and_conditions': forms.Textarea(attrs={'class':'form-control', 'maxlength': '5000'}),
             'hashtag_twitter': forms.TextInput(
                attrs={'placeholder': 'Ingresa aqui tu Hashtag. Por defecto es #TuComercio.', 'class': 'form-control', 'maxlength': '25',
                       'pattern' : '|^[a-zA-ZñÑ]*$|', 'title':'Ingrese solo caracteres permitidos'}),
             'social_networks': forms.CheckboxSelectMultiple(),
             'color_button': forms.TextInput(attrs={'placeholder':'000000','value':"#1ab394",  'class':'form-control','autocomplete':'off',
                                                    'maxlength': '7','type':'color'}),
        }

    def __init__(self, user=None, **kwargs):
        super(OfferForm, self).__init__(**kwargs)
        if user:
            self.fields['user_share'].queryset = UserShare.objects.filter(user=user)

class CouponPromotiontForm(ModelForm):
    class Meta:
        model = ClientOffer
        fields = ['email','name']
        widgets = {
            'email': forms.TextInput(attrs={'placeholder': 'Email', 'required': True,
                       'class': 'form-control', 'type': 'email'}),
            'name': forms.TextInput(
                attrs={'placeholder': 'Nombre', 'required': True, 'class': 'form-control'}),
        }

class PromotionCouponCheckForm(forms.Form):
    users_share = forms.ModelChoiceField(queryset=UserShare.objects.all(),widget=forms.Select(attrs={
        'class':'form-control m-b'}))
    offer = forms.ModelChoiceField(queryset=Offer.objects.all(),widget=forms.Select(attrs={
        'class':'form-control m-b'}))
    code = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Código de Oferta'}))

    def __init__(self, user=None,*args, **kwargs):
        super(PromotionCouponCheckForm,self).__init__(*args,**kwargs)
        self.fields['offer'].choices = Offer.objects.none()
        if user:
            self.fields['users_share'].queryset = UserShare.objects.filter(user=user)
