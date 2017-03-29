import csv

from django.conf import settings
from django.contrib.sites.shortcuts import get_current_site
from django.core.urlresolvers import reverse
from django.http import Http404, request
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.views.generic import TemplateView, FormView
from datetime import *

from pip._vendor import requests

from accounts.models import _generate_code
from share.emails import email_premium, email_free, email_confirm_email
from share.forms import *
from share.models import UserShare,Obtained,Used,LimitCustomer, \
    CouponOffer, Offer, ClientOffer, CodeValidatorClientOffer


class UserShareAll(TemplateView):
    template_name = 'share_user_all.html'

    def get_context_data(self, **kwargs):
        context = super(UserShareAll, self).get_context_data(**kwargs)
        context['users_share'] = UserShare.objects.filter(user=self.request.user)
        return context


class UserShareNew(FormView):
    template_name = 'share_user_new.html'
    form_class = UserShareForm

    def get(self, request, **kwargs):
        context = super(UserShareNew, self).get_context_data(**kwargs)
        user = self.request.user

        users_share = UserShare.objects.filter(user=user)

        if user.get_plan().is_free() and len(users_share)==1:
            return HttpResponseRedirect(reverse('pay_plans'))
        elif user.get_plan().is_premium() and len(users_share)==100:
            context['limit_commerce'] = True

        return render(request,self.template_name,context)

    def form_valid(self, form):
        user_share = form.save(commit=False)
        user_share.set_user(self.request.user)
        user_share.save()
        return super(UserShareNew, self).form_valid(form)

    def get_success_url(self):
        return reverse('share_offer_all')


def UserShareEdit(request,pk_user_share):
    template_name = 'share_user_new.html'
    user = request.user
    context={}
    user_share = UserShare.objects.get(pk=pk_user_share)

    if user == user_share.get_user():
        if request.method == 'POST':
            form = UserShareForm(request.POST)
            if form.is_valid():
                user_share = UserShare.objects.get(id=pk_user_share)
                user_share.setUserShare(form.save(commit=False))
                user_share.save()
                return reverse('share_user_all')
        else:
            context['form'] = UserShareForm(instance=user_share)
            context['us_id'] = user_share.id
            context['edit'] = True
            return render(request=request,template_name=template_name,context=context)
    raise Http404


def UserShareDeleted(request,pk_user_share):
    user_share = UserShare.objects.get(id=pk_user_share)
    if request.user != user_share.get_user():
        raise Http404

    user_share.delete()
    return HttpResponseRedirect(reverse('share_user_all'))


class OfferAll(TemplateView):
    template_name = 'share_offer_all.html'

    def get_context_data(self, **kwargs):
        context = super(OfferAll, self).get_context_data(**kwargs)
        user = self.request.user
        users_share = UserShare.objects.get(id=user)

        if user != users_share.first().get_user():
            raise Http404

        offers = []
        for user_share in users_share:
            offers+= Offer.objects.filter(user_share=user_share).order_by('-name')

        for o in offers:
            o.verify_date()

        context['offers'] = offers

        return context


def OfferList(request, pk_user_share):
    template_name = 'share_offer_list.html'

    user = request.user
    user_share = UserShare.objects.get(id=pk_user_share)

    if user != user_share.get_user():
        raise Http404

    offers = Offer.objects.filter(user_share=user_share).order_by('-name')
    for o in offers:
        o.verify_date()

    context = {}
    context['offers'] = offers

    return render(request=request,template_name=template_name, context=context)


class OfferNew(FormView):
    template_name = 'share_offer_new.html'
    form_class = OfferForm

    def get(self,request, **kwargs):
        user = request.user
        context = {'form':OfferForm(user=user)}

        users_share = UserShare.objects.filter(user=user)
        context['exist_user_share'] = (len(users_share)>0)

        if user.get_plan().is_free():
            offer = []
            for us in users_share:
                offer += Offer.objects.filter(user_share=us)
            if len(offer)==1:
                return HttpResponseRedirect(reverse('pay_plans'))

        return render(request,self.template_name,context)

    def form_valid(self, form):
        offer = form.save(commit=False)

        if not offer.is_date_valid():
            form.add_error("date_finish", "La fecha debe ser posterior a la actual")
            return super(OfferNew, self).form_invalid(form)

        offer.set_active()
        offer.save(force_insert=True)
        self.request.session['pk_offer'] = offer.id
        return super(OfferNew, self).form_valid(form)

    def get_success_url(self):
        return reverse('share_offer_preview')


def OfferEdit(request, pk_offer):
    offer = Offer.objects.get(id=pk_offer)

    if request.user != offer.get_user_share().get_user():
        raise Http404

    if request.method == 'POST':
        form = OfferForm(data=request.POST,files=request.FILES)
        if form.is_valid():
            offer.set_offer(form.save(commit=False),form.cleaned_data['social_networks'])
            offer.active()

            if offer.is_date_valid():
                offer.save()
                request.session['pk_offer'] = offer._get_pk_val()
                return HttpResponseRedirect(reverse('share_offer_preview'))
            else:
                form.add_error("date_finish", "La fecha debe ser posterior a la actual")
    else:
        form = OfferForm(instance=offer,user=request.user)

    context = {'form':form, 'exist_user_share':True,'edit':True,'offer':offer}
    return render(request,'share_offer_new.html',context)



class OfferPreview(TemplateView):
    template_name = 'share_offer_preview.html'

    def get_context_data(self, **kwargs):
        context = super(OfferPreview, self).get_context_data(**kwargs)
        user = self.request.user

        pk_offer = int(self.request.session['pk_offer'])
        offer = Offer.objects.get(id=pk_offer)

        if user != offer.get_user_share().get_user():
            raise Http404

        context['offer'] = offer

        if settings.PRODUCTION:
            r = requests.post("https://www.googleapis.com/urlshortener/v1/url",
                              params={"key": "AIzaSyBjBkKdDRQhc1aWkZTcspgUhgQ2a2SWFG8"},
                              data='{"longUrl": "%s%s }' % (get_current_site(request=request),offer.get_url_relative()),
                              headers={"Content-Type": "application/json"})
            url = (r.json()["id"])
            context['url_complet'] = url
        else:
            context['url_complet'] = get_current_site(request=request).domain+'/%s' % offer.get_hex()

        return context


def OfferCouponObtained(request,pk_offer):
    offer = Offer.objects.get(id=pk_offer)

    if request.user != offer.get_user_share().get_user():
        raise Http404

    return render(request, 'share_coupon_obtained.html', {'offer': offer})



def OfferFinished(request,pk_offer):
    offer = Offer.objects.get(id=pk_offer)

    if request.user != offer.user_share.user:
        raise Http404

    offer.finished()
    offer.save()

    return HttpResponseRedirect(reverse('share_offer_all'))


def OfferDeleted(request,pk_offer):
    offer = Offer.objects.get(id=pk_offer)

    if request.user != offer.user_share.user:
        raise Http404

    offer.delete()
    return HttpResponseRedirect(reverse('share_offer_all'))


def OfferActive(request,pk_offer):
    offer = Offer.objects.get(id=pk_offer)

    if request.user != offer.user_share.user:
        raise Http404

    if offer.get_status().is_limit_customer():
        return HttpResponseRedirect(reverse('pay_plans'))

    offer.active()
    offer.verify_date()

    return HttpResponseRedirect(reverse('share_offer_all'))

def ShowPreviewOffer(request,pk_offer):
    request.session['pk_offer'] = pk_offer
    return HttpResponseRedirect(reverse('share_offer_preview'))


class CouponsOffer(TemplateView):
    template_name = 'share_client.html'

    def get_context_data(self,pk_offer, **kwargs):
        context = super(CouponsOffer, self).get_context_data(**kwargs)
        user = self.request.user

        offer = Offer.objects.get(id=pk_offer)

        if user != offer.get_user_share().get_user():
            raise Http404

        coupons = CouponOffer.objects.filter(offer=offer)
        set_context_coupons(context, coupons)

        context['offer'] = offer
        context['coupons'] = coupons
        context['url_complet'] = '%s/%s' %(get_current_site(request=request),offer.get_hex())
        return context


def ClientUnsubscribe(request):
    cod = request.GET.get('cod','')
    client = ClientOffer.objects.get(email=cod)
    client.set_subscribe_email(False)
    client.save()
    return render(request, 'share_client_unsubscribe.html', {'email': client.email})

def ClientVerifyEmail(request):
    code = request.GET.get('code', '')
    code = code[2:len(code) - 1]
    code_validator = CodeValidatorClientOffer.objects.filter(code=code)

    # Handle other error responses from API
    if len(code_validator) != 1:
        return render(request,'share_client_not_confirmed_email.html')

    client = code_validator.first().client_promotion.activate()

    code = CodeValidatorClientOffer.objects.filter(client_promotion=client)
    code.delete()

    return render(request,'share_client_confirm_email.html')





class CouponAll(TemplateView):
    template_name = 'share_client_all.html'

    def get_context_data(self, **kwargs):
        context = super(CouponAll, self).get_context_data(**kwargs)
        user = self.request.user

        # Code custom here
        users_share = UserShare.objects.filter(user=user)
        offers = []
        for us in users_share:
            offers+= Offer.objects.filter(user_share=us)

        coupons = []
        for offer in offers:
            coupons += CouponOffer.objects.filter(offer=offer)

        set_context_coupons(context,coupons)

        context['coupons'] = coupons
        context['users_share'] = users_share
        context['offers'] = offers

        return context

def set_context_coupons(context,coupons):
    obtained = 0
    used = 0
    coupons_used = []
    coupons_obtained = []
    for cop in coupons:
        if cop.get_status().is_used():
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
    if user.get_plan.is_inicia():
        return HttpResponseRedirect(reverse('pay_plans'))


    users_share = UserShare.objects.filter(user=user)
    offers = []
    for us in users_share:
        offers += Offer.objects.filter(user_share=us)

    coupons = []
    for offer in offers:
        coupons += CouponOffer.objects.filter(offer=offer)

    dic_clientes = {}
    # Creamos el objeto Httpresponse con la cabecera CSV apropiada.
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=clientes.csv'

    # Creamos un escritor CSV usando a HttpResponse como "fichero"
    writer = csv.writer(response)
    writer.writerow(['Email', 'Cliente'])
    for coup in coupons:

        if coup.get_client_offer.get_email not in dic_clientes:
            dic_clientes[coup.get_client_offer.get_email] = [coup.get_client_offer.get_name]
            writer.writerow([coup.get_client_offer.get_email, coup.get_client_offer.get_name])

    return response


def ClientsOfferDownloadCsv(request,pk_offer):

    offers = Offer.objects.filter(id=pk_offer)

    if len(offers)>0 and request.user != offers.first().get_user_share().get_user():
        raise Http404

    coupons = []
    for offer in offers:
        coupons += CouponOffer.objects.filter(offer=offer)

    dic_clientes = {}
    # Creamos el objeto Httpresponse con la cabecera CSV apropiada.
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=clientes.csv'

    # Creamos un escritor CSV usando a HttpResponse como "fichero"
    writer = csv.writer(response)
    writer.writerow(['Email', 'Cliente'])
    for coup in coupons:

        if coup.get_client_offer.get_email not in dic_clientes:
            dic_clientes[coup.get_client_offer.get_email] = [coup.get_client_offer.get_name]
            writer.writerow([coup.get_client_offer.get_email, coup.get_client_offer.get_name])

    return response


class OfferAll(TemplateView):
    template_name = 'share_offer_all.html'

    def get_context_data(self, **kwargs):
        context = super(OfferAll, self).get_context_data(**kwargs)
        user = self.request.user

        # Code custom here
        users_share = UserShare.objects.filter(user=user).order_by('-name')

        if len(users_share)>0 and user != users_share.first().get_user():
            raise Http404

        offers = []
        for us in users_share:
            aux = Offer.objects.filter(user_share=us).order_by('-name')
            for pro in aux:
                pro.verify_date()
            offers+= aux


        extension = '/share/'
        context['url'] = extension
        context['url_complet'] = get_current_site(self.request)

        context['users_share'] = users_share
        context['offers'] = offers
        return context


def PromotionCouponFormWithoutData(request, offer):
        offer.verify_date()

        if offer.get_status().is_active() and not offer.get_enter_data():
            coupon = CouponOffer(client_offer=None,offer=offer,status = Obtained.objects.all().first())
            coupon.save()
            return render(request, 'share_coupon_obtained.html', {'offer': offer, 'coupon': coupon})
        else:
            return render(request, 'share_coupon_finish.html', {'offer': offer, })


def PromotionCouponForm(request,id_promotion_hex):
    #Obtiene la oferta
    id_promotion = int("0x%s"%id_promotion_hex, 16)-1000
    offer = Offer.objects.get(id=id_promotion)

    #Obtiene el usuario de la oferta
    user_share = offer.get_user_share()
    #Verifica que no alla caducado
    offer.verify_date()
    #Verifica que esta activa
    if offer.get_status().is_active():
        if request.method == 'POST':

            if not offer.get_enter_data():
                return PromotionCouponFormWithoutData(request, offer)

            form = CouponPromotiontForm(request.POST)
            if form.is_valid():
                #Verifica que no exista ya el cliente
                client = form.save(commit=False)
                client_aux = ClientOffer.objects.filter(email=client.email)
                if len(client_aux)==0:
                    client.save()
                    client.set_code()
                    client.save()
                else:
                    client = client_aux.first()
                #Crea el coupon
                coup_aux = CouponOffer.objects.filter(client_offer=client,offer=offer)
                if len(coup_aux)==0 or coup_aux.first().get_status().is_obtained():
                    if len(coup_aux)==0:
                        coupon = CouponOffer(offer=offer,status = Obtained.objects.all().first(),client_offer=client)
                        coupon.save()

                        offer.add_coupon()
                        offer.save()

                    else:
                        coupon = coup_aux.first()

                    if offer.get_check_email() and  not coupon.get_client_offer().get_verified():
                        code = CodeValidatorClientOffer.objects.filter(client_offer=client)
                        if len(code)>0:
                            code.delete()

                        code = CodeValidatorClientOffer(code=_generate_code(), client_offer=client)
                        code.save()
                        email_confirm_email(coupon,user_share,code)

                    if client.get_subscribe_email():
                        if user_share.get_user().get_plan().is_free():
                            email_free(coupon,user_share)
                        else:
                            email_premium(coupon,user_share)

                    return render(request,'share_coupon_obtained.html',{'offer':offer,'coupon':coupon})

                else:
                    return render(request,'share_coupon_used.html',{'offer':offer,'coupon':coup_aux.first()})
        else:
            form = CouponPromotiontForm()
        return render(request,'share_coupon.html',{'form':form,'offer':offer})
    else:
        return render(request,'share_coupon_finish.html',{'offer':offer,})


def TermsAndConditionsPromotion(request,pk_offer):
    offer = Offer.objects.get(id=pk_offer)
    return render(request,'share_offer_tyc.html',{'offer':offer})


class MetricasView(TemplateView):
    template_name = 'share_metrics.html'

    def get(self,request, **kwargs):
        context = super(MetricasView, self).get_context_data(**kwargs)
        user = self.request.user

        users_share= UserShare.objects.filter(user=user)
        offers = []
        for us in users_share:
            offers += Offer.objects.filter(user_share=us)

        coupons = []
        coupons_month = []
        prom_actives = 0
        prom_finished = 0
        for offer in offers:
            coupons += CouponOffer.objects.filter(offer=offer)
            coupons_month += CouponOffer.objects.filter(offer=offer,date__month=datetime.now().month)
            if offer.get_status().is_active():
                prom_actives += 1
            elif offer.get_status().is_finished():
                prom_finished += 1

        sales_totals = 0
        for cou in coupons:
            if cou.get_status().is_used():
                sales_totals += 1

        sales_month = 0
        for coup in coupons_month:
            if coup.get_status().is_used():
                sales_month += 1

        context['users_share'] = len(users_share)
        context['offers'] = len(offers)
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
    if request.method == 'POST':
        form = PromotionCouponCheckForm(data=request.POST,user=user)
        if form.is_valid():
            offer = form.cleaned_data['offer']
            code = form.cleaned_data['code'].lower()
            client = ClientOffer.objects.filter(code=code)

            if len(client) == 1:
                client = client.first()
                coupon = CouponOffer.objects.filter(offer=offer,client_promotion=client)

                if len(coupon) > 0 and coupon.first().client_promotion.verified:

                    coupon = coupon.first()

                    if coupon.status.is_obtained():
                        coupon.status = Used.objects.all().first()
                        form = PromotionCouponCheckForm(user=user)
                        coupon_check = True
                        coupon.uses += 1
                        coupon.save()

                    else:
                        if coupon.get_offer().get_limit_for_person()!=None and coupon.get_uses() +1 > coupon.get_offer().get_limit_for_person():
                            coupon_not_check =True
                            coupon_limit_error = True
                        elif coupon.get_offer().get_limit_for_person()!=None and coupon.get_uses() +1 == coupon.get_offer().get_limit_for_person():
                            coupon.add_uses()
                            coupon.save()
                            coupon_check = True
                            coupon_limit_warning = True
                            coupon_used = True
                        else:
                            coupon.add_uses()
                            coupon.save()
                            coupon_used = True
                    uses = coupon.get_uses()

                else:
                    coupon_not_check = True
                    coupon_valid_email = coupon.first().client_offer.get_verified() if len(coupon)==1 else "True"
            else:
                coupon_not_check = True

            coupons = CouponOffer.objects.filter(offer=offer, status=Used.objects.all().first())
            if user.plan.isInicia() and len(coupons)>50:
                limit_coupon = True
                offer.set_status(LimitCustomer.objects.all().first())
                offer.save()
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

    return render(request,'share_client_check.html',context)




