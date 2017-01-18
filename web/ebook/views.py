from django.shortcuts import render
from ebook.forms import FormularioEbook
from home.functions import enviarEmail
from ebook.models import EbookDescarga

# Create your views here.
def ebook(request):

    if request.method=='POST':
        form = FormularioEbook(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']
            enviarEmail(asunto="Libro Ebook", email=email,mensaje="Soy un ebook de lo mas cool")
            if len(EbookDescarga.objects.filter(email=email))==0:
                lector = EbookDescarga(nombre=nombre, email=email)
                lector.save()
            return render(request,'libro_ebook_descarga.html')
    else:
        form = FormularioEbook()

    return render(request,'libro_ebook_formulario.html',{'form':form})


