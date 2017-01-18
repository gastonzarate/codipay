from django.forms import ModelForm
from accounts.models import MyUser


class MyUserForm(ModelForm):
    class Meta:
        model = MyUser
        fields = ['first_name','last_name','company','photo']