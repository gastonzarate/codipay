import csv

from django.core.urlresolvers import reverse
from django.http import Http404, request
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.views.generic import TemplateView, FormView
from datetime import *

from pip._vendor import requests

from accounts.models import _generate_code
from codeqr.emails import email_premium, email_free, email_promotion_new, email_confirm_email
from codeqr.forms import *
from home.functions import variablesDashboard
from codeqr.models import Commerce,Promotion,Active,Finished,Obtained,Used,CouponPromotion,LimitCustomer, \
    CodeValidatorClientPromotion


class CommerceView(TemplateView):
    template_name = 'codeqr_commerce.html'

    def get_context_data(self, **kwargs):
        context = super(CommerceView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)
        #Code custom here
        context['commerces'] = Commerce.objects.filter(user=self.request.user)
        return context

class PromotionView(TemplateView):
    template_name = 'codeqr_promotion.html'

    def get_context_data(self, **kwargs):
        context = super(PromotionView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        #Code custom here
        commerce = Commerce.objects.get(id=self.request.GET.get('id_commerce', ''))

        if user != commerce.user:
            raise Http404

        promotions = Promotion.objects.filter(commerce=commerce).order_by('-promotion')
        for pro in promotions:
            pro.verify_date()

        context['promotions'] = promotions


        context['url_complet'] = 'www.codipay.co'

        return context


class CouponView(TemplateView):
    template_name = 'codeqr_client.html'

    def get_context_data(self, **kwargs):
        context = super(CouponView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        # Code custom here
        promotion = Promotion.objects.get(id=self.request.GET.get('id_promotion',''))

        if user != promotion.commerce.user:
            raise Http404

        coupons=CouponPromotion.objects.filter(promotion=promotion)
        set_context_coupons(context, coupons)

        context['promotion'] = promotion
        context['id_promotion'] = promotion.id
        context['name_promotion'] = promotion.promotion
        context['coupons'] = coupons
        context['url_complet'] = 'www.codypay.co/%s' %promotion.get_hex()
        return context


def FinishedPromotion(request):
    id_promotion = request.GET.get('id_promotion', '')
    promotion = Promotion.objects.get(id=id_promotion)

    if request.user != promotion.commerce.user:
        raise Http404

    promotion.status = Finished.objects.all().first()
    promotion.save()
    url = "%s?id_commerce=%i" %(reverse('codeqr_promotion'),promotion.commerce_id)
    return HttpResponseRedirect(url)

def DeletedPromotion(request):
    id_promotion = request.GET.get('id_promotion', '')
    promotion = Promotion.objects.get(id=id_promotion)

    if request.user != promotion.commerce.user:
        raise Http404

    url = "%s?id_commerce=%i" %(reverse('codeqr_promotion'),promotion.commerce_id)
    promotion.delete()
    return HttpResponseRedirect(url)


def ActivePromotion(request):
    id_promotion = request.GET.get('id_promotion', '')
    promotion = Promotion.objects.get(id=id_promotion)

    if request.user != promotion.commerce.user:
        raise Http404

    if promotion.status.isLimitCustomer():
        return HttpResponseRedirect(reverse('pay_plans'))

    promotion.status = Active.objects.all().first()
    promotion.save()

    promotion.verify_date()

    url = "%s?id_commerce=%i" %(reverse('codeqr_promotion'),promotion.commerce_id)
    return HttpResponseRedirect(url)


class CommerceNewForm(FormView):
    template_name = 'codeqr_commerce_new.html'
    form_class = CommerceForm

    def get(self, request, **kwargs):
        context = super(CommerceNewForm, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        #Verificacion de plan
        if user.plan==None:
            return HttpResponseRedirect(reverse('pay_plans'))
        commerce = Commerce.objects.filter(user=self.request.user)

        if user.plan.isInicia() and len(commerce)==1:
            return HttpResponseRedirect(reverse('pay_plans'))
        # elif user.plan.isEscala() and len(commerce) == 3:
        #     return HttpResponseRedirect(reverse('pay_plans'))
        elif user.plan.isCrece() and len(commerce)==10:
            context['limit_commerce'] = True

        return render(request,self.template_name,context)

    def form_valid(self, form):
        user = self.request.user

        commerce = form.save(commit=False)
        commerce.user = self.request.user
        commerce.save()
        return super(CommerceNewForm, self).form_valid(form)

    def get_success_url(self):
        return reverse('codeqr_promotion_new')


class CommerceEditForm(FormView):
    template_name = 'codeqr_commerce_new.html'
    form_class = CommerceForm

    def get_context_data(self, **kwargs):
        context = super(CommerceEditForm, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        id_commerce = self.request.GET.get('id_commerce','')
        commerce = Commerce.objects.get(id=id_commerce)

        if user != commerce.user:
            raise Http404

        context['form'] = CommerceForm(instance=commerce)
        context['edit'] = True
        context['id_commerce'] = id_commerce

        return context

    def form_valid(self, form):

        id_commerce = self.request.GET.get('id_commerce','')
        commerce = Commerce.objects.get(id=id_commerce)
        commerce.name_commerce = form.cleaned_data['name_commerce']
        commerce.city = form.cleaned_data['city']
        commerce.description_commerce = form.cleaned_data['description_commerce']

        commerce.save()
        return super(CommerceEditForm, self).form_valid(form)

    def get_success_url(self):
        return reverse('codeqr_commerce')


class PromotionNewForm(FormView):
    template_name = 'codeqr_promotion_new.html'
    form_class = PromotionForm

    def get(self,request, **kwargs):
        user = request.user
        context = {'form':PromotionForm(user=request.user)}
        context = variablesDashboard(context, user)

        if user.plan == None:
            return HttpResponseRedirect(reverse('pay_plans'))
        context['exist_commerce'] = (len(Commerce.objects.filter(user=self.request.user))>0)

        context['plan_inicia'] = user.plan.isInicia()


        if user.plan.isInicia():
            commerce = Commerce.objects.filter(user=self.request.user)
            promotion = []
            for com in commerce:
                promotion += Promotion.objects.filter(commerce=com)
            if len(promotion)==1:
                return HttpResponseRedirect(reverse('pay_plans'))

        return render(request,self.template_name,context)

    def form_valid(self, form):
        promotion = form.save(commit=False)

        if not promotion.is_date_valid():
            form.add_error("date_finish", "La fecha debe ser posterior a la actual")
            return super(PromotionNewForm, self).form_invalid(form)

        promotion.status = Active.objects.all().first()

        if promotion.commerce.user.plan.isInicia():
            promotion.background = None
            promotion.logo = None

        promotion.save(force_insert=True)

        email_promotion_new(promotion)

        self.request.session['id_promotion'] = promotion.id
        return super(PromotionNewForm, self).form_valid(form)

    def get_success_url(self):
        return reverse('codeqr_promotion_preview')


def PromotionEditForm(request,id_commerce,id_promotion):
    promotion = Promotion.objects.get(commerce_id=id_commerce,id=id_promotion)

    if request.user != promotion.commerce.user:
        raise Http404

    if request.method == 'POST':
        form = PromotionForm(data=request.POST,files=request.FILES)
        if form.is_valid():
            promotion.commerce = form.cleaned_data['commerce']
            promotion.promotion = form.cleaned_data['promotion']
            promotion.description_promotion = form.cleaned_data['description_promotion']
            promotion.limit_for_person = form.cleaned_data['limit_for_person']

            promotion.date_finish = form.cleaned_data['date_finish']
            promotion.terms_and_conditions = form.cleaned_data['terms_and_conditions']
            promotion.max_coupons = form.cleaned_data['max_coupons']
            promotion.hashtag_twitter = form.cleaned_data['hashtag_twitter']
            promotion.status = Active.objects.all().first()
            if not promotion.commerce.user.plan.isInicia():
                promotion.background = form.cleaned_data['background']
                promotion.logo = form.cleaned_data['logo']

            if promotion.is_date_valid():
                promotion.save()
                request.session['id_promotion'] = promotion.id
                return HttpResponseRedirect(reverse('codeqr_promotion_preview'))
            else:
                form.add_error("date_finish", "La fecha debe ser posterior a la actual")
    else:
        form = PromotionForm(instance=promotion,user=request.user)

    context = {'form':form, 'exist_commerce':True,'edit':True,
               'id_promotion': id_promotion, 'id_commerce':id_commerce,
               'plan_inicia':promotion.commerce.user.plan.isInicia(),
               'promotion':promotion}
    context = variablesDashboard(context,request.user)
    return render(request,'codeqr_promotion_new.html',context)


def PromotionCouponForm(request,id_promotion_hex):
    id_promotion = int("0x%s"%id_promotion_hex, 16)-1000
    promotion = Promotion.objects.get(id=id_promotion)
    commerce = promotion.commerce

    promotion.verify_date()

    if promotion.status.isActive():
        if request.method == 'POST':
            form = CouponPromotiontForm(request.POST)
            if form.is_valid():
                client = form.save(commit=False)
                client_aux = ClientPromotion.objects.filter(email=client.email)
                if len(client_aux)==0:
                    client.save()
                    client.set_code()
                    client.save()
                else:
                    client = client_aux.first()

                coup_aux = CouponPromotion.objects.filter(client_promotion=client,promotion=promotion)
                if len(coup_aux)==0 or coup_aux.first().status.isObtained():
                    if len(coup_aux)==0:
                        coupon = CouponPromotion(promotion = promotion,status = Obtained.objects.all().first(),client_promotion=client)
                        coupon.save()

                        aux = int(promotion.total_coupons) + 1
                        promotion.total_coupons = aux
                        if promotion.max_coupons!=None and  promotion.total_coupons >= promotion.max_coupons:
                            promotion.status = Finished.objects.all().first()

                        promotion.save()

                    else:
                        coupon = coup_aux.first()

                    if not coupon.client_promotion.verified:
                        code = CodeValidatorClientPromotion.objects.filter(client_promotion=client)
                        if len(code)>0:
                            code.delete()

                        code = CodeValidatorClientPromotion(code=_generate_code(), client_promotion=client)
                        code.save()
                        email_confirm_email(coupon,commerce,code)

                    if client.subscribe_email:
                        if commerce.user.plan.isInicia():
                            email_free(coupon,commerce)
                        else:
                            email_premium(coupon,commerce)

                    return render(request,'codeqr_coupon_obtained.html',{'promotion':promotion,'coupon':coupon})

                else:
                    return render(request,'codeqr_coupon_used.html',{'promotion':promotion,'coupon':coup_aux.first()})
        else:
            form = CouponPromotiontForm()
        return render(request,'codeqr_coupon.html',{'form':form,'promotion':promotion})
    else:
        return render(request,'codeqr_coupon_finish.html',{'promotion':promotion,})


def ClientVerifyEmail(request):
    code = request.GET.get('code', '')
    code = code[2:len(code) - 1]
    code_validator = CodeValidatorClientPromotion.objects.filter(code=code)

    # Handle other error responses from API
    if len(code_validator) != 1:
        return render(request,'codeqr_client_not_confirmed_email.html')

    client = code_validator.first().client_promotion.activate()

    code = CodeValidatorClientPromotion.objects.filter(client_promotion=client)
    code.delete()

    return render(request,'codeqr_client_confirm_email.html')

def ClientUnsubscribe(request):
    cod = request.GET.get('cod','')
    client = ClientPromotion.objects.get(email=cod)
    client.subscribe_email = False
    client.save()
    return render(request, 'codeqr_client_unsubscribe.html', {'email': client.email})


def ShowPreviewPromotionView(request,id_promotion):
    request.session['id_promotion'] = id_promotion
    return HttpResponseRedirect(reverse('codeqr_promotion_preview'))


class PreviewPromotionView(TemplateView):
    template_name = 'codeqr_preview.html'

    def get_context_data(self, **kwargs):
        context = super(PreviewPromotionView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        id_promotion = int(self.request.session['id_promotion'])
        promotion = Promotion.objects.get(id=id_promotion)

        if user != promotion.commerce.user:
            raise Http404

        id_commerce = promotion.commerce.id

        context['url_obtained'] = '/codeqr/promotion/%i/%i/' % (id_commerce, id_promotion)
        context['url'] = "/%s"  %promotion.get_hex()
        context['id_commerce'] = id_commerce
        context['id_promotion'] = id_promotion
        context['promotion'] = promotion

        if settings.PRODUCTION:
            r = requests.post("https://www.googleapis.com/urlshortener/v1/url",
                              params={"key": "AIzaSyBjBkKdDRQhc1aWkZTcspgUhgQ2a2SWFG8"},
                              data='{"longUrl": "www.codipay.co/%s }' % promotion.get_hex(),
                              headers={"Content-Type": "application/json"})
            url = (r.json()["id"])
            context['url_complet'] = url
        else:
            context['url_complet'] = 'www.codipay.co/%s' % promotion.get_hex()

        return context


def PromotionCouponObtained(request,id_commerce,id_promotion):

    commerce = Commerce.objects.get(id=id_commerce)

    if request.user != commerce.user:
        raise Http404

    promotion = Promotion.objects.get(commerce=commerce,id=id_promotion)
    freeuser = promotion.commerce.user.plan.isInicia()

    return render(request, 'codeqr_coupon_obtained.html', {'promotion': promotion,
                                                           'freeuser': freeuser,
                                                           'id_commerce':id_commerce,
                                                           'id_promotion':id_promotion,})


class CouponAllView(TemplateView):
    template_name = 'codeqr_client_all.html'

    def get_context_data(self, **kwargs):
        context = super(CouponAllView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        # Code custom here
        commerce = Commerce.objects.filter(user=self.request.user)
        promotion = []
        for com in commerce:
            promotion+= Promotion.objects.filter(commerce=com)

        coupons = []
        for pro in promotion:
            coupons += CouponPromotion.objects.filter(promotion=pro)

        set_context_coupons(context,coupons)

        context['coupons'] = coupons
        context['commerce'] = commerce
        context['promotion'] = promotion

        return context

def set_context_coupons(context,coupons):
    obtained = 0
    used = 0
    coupons_used = []
    coupons_obtained = []
    for cop in coupons:
        if cop.status.isUsed():
            used += 1
            coupons_used += [cop]
        else:
            obtained += 1
            coupons_obtained += [cop]

    context['used'] = used
    context['obtained'] = obtained
    context['coupons_used'] = coupons_used
    context['coupons_obtained'] = coupons_obtained


def ClientsDownloadCsv(request):
    user = request.user
    if user.plan.isInicia():
        return HttpResponseRedirect(reverse('pay_plans'))


    commerce = Commerce.objects.filter(user=user)
    promotion = []
    for com in commerce:
        promotion += Promotion.objects.filter(commerce=com)

    coupons = []
    for pro in promotion:
        coupons += CouponPromotion.objects.filter(promotion=pro)

    dic_clientes = {}
    # Creamos el objeto Httpresponse con la cabecera CSV apropiada.
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=clientes.csv'

    # Creamos un escritor CSV usando a HttpResponse como "fichero"
    writer = csv.writer(response)
    writer.writerow(['Email', 'Cliente'])
    for coup in coupons:

        if coup.client_promotion.email not in dic_clientes:
            dic_clientes[coup.client_promotion.email] = [coup.client_promotion.name]
            writer.writerow([coup.client_promotion.email, coup.client_promotion.name])

    return response

def ClientsPromotionDownloadCsv(request,id_promotion):

    promotion = Promotion.objects.filter(id=id_promotion)

    if len(promotion)>0 and request.user != promotion[0].commerce.user:
        raise Http404

    coupons = []
    for pro in promotion:
        coupons += CouponPromotion.objects.filter(promotion=pro)

    dic_clientes = {}
    # Creamos el objeto Httpresponse con la cabecera CSV apropiada.
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=clientes.csv'

    # Creamos un escritor CSV usando a HttpResponse como "fichero"
    writer = csv.writer(response)
    writer.writerow(['Email', 'Cliente'])
    for coup in coupons:

        if coup.client_promotion.email not in dic_clientes:
            dic_clientes[coup.client_promotion.email] = [coup.client_promotion.name]
            writer.writerow([coup.client_promotion.email, coup.client_promotion.name])

    return response


class PromotionAllView(TemplateView):
    template_name = 'codeqr_promotion_all.html'

    def get_context_data(self, **kwargs):
        context = super(PromotionAllView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        # Code custom here
        commerce = Commerce.objects.filter(user=self.request.user).order_by('-name_commerce')

        if len(commerce)>0 and user != commerce[0].user:
            raise Http404

        promotion = []
        for com in commerce:
            aux = Promotion.objects.filter(commerce=com).order_by('-promotion')
            for pro in aux:
                pro.verify_date()
            promotion+= aux


        extension = '/codeqr/'
        context['url'] = extension
        context['url_complet'] = 'www.codipay.co/'

        context['commerce'] = commerce
        context['promotions'] = promotion
        return context


def PromotionCouponCheck(request):
    coupon_check = False
    coupon_not_check = False
    coupon_used = False
    coupon_limit_error = False
    coupon_valid_email= True
    coupon_limit_warning = False
    user = request.user
    uses = 0

    context={}
    context = variablesDashboard(context,user)
    if request.method == 'POST':
        form = PromotionCouponCheckForm(data=request.POST,user=user)
        if form.is_valid():
            promotion = form.cleaned_data['promotion']
            code = form.cleaned_data['code'].lower()
            client = ClientPromotion.objects.filter(code=code)

            if len(client) == 1:
                client = client.first()
                coupon = CouponPromotion.objects.filter(promotion=promotion,client_promotion=client)

                if len(coupon) > 0 and coupon.first().client_promotion.verified:

                    coupon = coupon.first()

                    if coupon.status.isObtained():
                        coupon.status = Used.objects.all().first()
                        form = PromotionCouponCheckForm(user=user)
                        coupon_check = True
                        coupon.uses += 1
                        coupon.save()

                    else:
                        if coupon.promotion.limit_for_person!=None and coupon.uses +1 > coupon.promotion.limit_for_person:
                            coupon_not_check =True
                            coupon_limit_error = True
                        elif coupon.promotion.limit_for_person!=None and coupon.uses +1 == coupon.promotion.limit_for_person:
                            coupon.uses += 1
                            coupon.save()
                            coupon_check = True
                            coupon_limit_warning = True
                            coupon_used = True
                        else:
                            coupon.uses += 1
                            coupon.save()
                            coupon_used = True
                    uses = coupon.uses

                else:
                    coupon_not_check = True
                    coupon_valid_email = coupon.first().client_promotion.verified if len(coupon)==1 else "True"
            else:
                coupon_not_check = True

            if user.plan.isInicia() or user.plan.isCrece():
                coupons = CouponPromotion.objects.filter(promotion=promotion, status=Used.objects.all().first())
                if user.plan.isInicia() and len(coupons)>50:
                    limit_coupon = True
                    promotion.status = LimitCustomer.objects.all().first()
                    promotion.save()
                # if user.plan.isCrece() and len(coupons)>1000:
                #     limit_coupon = True
                #     promotion.status = LimitCustomer.objects.all().first()
                #     promotion.save()
    else:
        form = PromotionCouponCheckForm(user=user)

    context['form']=form
    context['coupon_check'] = coupon_check
    context['coupon_not_check'] = coupon_not_check
    context['coupon_used'] = coupon_used
    context['coupon_limit_warning'] = coupon_limit_warning
    context['coupon_valid_email'] = coupon_valid_email
    context['coupon_limit_error'] = coupon_limit_error
    context['uses'] = uses

    return render(request,'codeqr_client_check.html',context)


def CommerceDeleted(request):
    id_commerce = request.GET.get('id_commerce','')
    commerce = Commerce.objects.get(id=id_commerce)
    if request.user != commerce.user:
        raise Http404

    commerce.delete()
    return HttpResponseRedirect(reverse('codeqr_commerce'))



class MetricasView(TemplateView):
    template_name = 'codeqr_metrics.html'

    def get(self,request, **kwargs):
        context = super(MetricasView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)


        if user.plan == None or user.plan.isInicia():
            return HttpResponseRedirect(reverse('pay_plans'))
        #Code custom here

        commerce = Commerce.objects.filter(user=self.request.user)
        promotion = []
        for com in commerce:
            promotion += Promotion.objects.filter(commerce=com)

        coupons = []
        coupons_month = []
        prom_actives = 0
        prom_finished = 0
        for pro in promotion:
            coupons += CouponPromotion.objects.filter(promotion=pro)
            coupons_month += CouponPromotion.objects.filter(promotion=pro,date__month=datetime.now().month)
            if pro.status.isActive():
                prom_actives += 1
            elif pro.status.isFinished():
                prom_finished += 1

        sales_totals = 0
        for cou in coupons:
            if cou.status.isUsed():
                sales_totals += 1

        sales_month = 0
        for coup in coupons_month:
            if coup.status.isUsed():
                sales_month += 1

        context['commerces'] = len(commerce)
        context['promotions'] = len(promotion)
        context['prom_actives'] = prom_actives
        context['prom_finished'] = prom_finished
        context['reg_totals'] = len(coupons)
        context['reg_month'] = len(coupons_month)
        context['sales_totals'] = sales_totals
        context['sales_month'] = sales_month
        if len(coupons) !=0:
            context['sales_percent'] = (sales_totals * 100) / len(coupons)
        else:
            context['sales_percent'] = 0

        return render(request,self.template_name,context)

def TermsAndConditionsPromotion(request,id_promotion):
    promotion = Promotion.objects.get(id=id_promotion)
    return render(request,'codeqr_promotion_tyc.html',{'promotion':promotion})