from django.core.urlresolvers import reverse
from django.http import Http404
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.template import Context
from django.template.loader import get_template
from django.views.generic import TemplateView, FormView
from datetime import *

from codeqr.forms import *
from home.functions import variablesDashboard, send_email
from codeqr.models import Commerce,Promotion,Active,Finished,Obtained,Used,CouponPromotion,LimitCustomer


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
        context['promotions'] = Promotion.objects.filter(commerce=commerce)
        extension = '/codeqr/%i/' % (commerce.id)
        context['url'] = extension
        context['url_complet'] = 'www.codipay.co' + extension

        return context


class CouponView(TemplateView):
    template_name = 'codeqr_client.html'

    def get_context_data(self, **kwargs):
        context = super(CouponView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        # Code custom here
        promotion = Promotion.objects.get(id=self.request.GET.get('id_promotion',''))
        context['coupons'] = CouponPromotion.objects.filter(promotion=promotion)
        extension = '/codeqr/%i/%i/' % (promotion.commerce.id, promotion.id)
        context['url_complet'] = 'www.codypay.co' + extension
        return context


def FinishedPromotion(request):
    id_promotion = request.GET.get('id_promotion', '')
    promotion = Promotion.objects.get(id=id_promotion)
    promotion.status = Finished.objects.all().first()
    promotion.save()
    url = "%s?id_commerce=%i" %(reverse('codeqr_promotion'),promotion.commerce_id)
    return HttpResponseRedirect(url)

def DeletedPromotion(request):
    id_promotion = request.GET.get('id_promotion', '')
    promotion = Promotion.objects.get(id=id_promotion)
    url = "%s?id_commerce=%i" %(reverse('codeqr_promotion'),promotion.commerce_id)
    promotion.delete()
    return HttpResponseRedirect(url)


def ActivePromotion(request):
    id_promotion = request.GET.get('id_promotion', '')
    promotion = Promotion.objects.get(id=id_promotion)
    if promotion.status.isLimitCustomer():
        return HttpResponseRedirect(reverse('pay_plans'))

    promotion.status = Active.objects.all().first()
    promotion.save()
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
        elif user.plan.isEscala() and len(commerce) == 3:
            return HttpResponseRedirect(reverse('pay_plans'))
        elif user.plan.isEscala() and len(commerce)==10:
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
        context = super(PromotionNewForm, self).get_context_data(**kwargs)
        user = request.user

        context = variablesDashboard(context, user)
        if user.plan == None:
            return HttpResponseRedirect(reverse('pay_plans'))
        context['exist_commerce'] = (len(Commerce.objects.filter(user=self.request.user))>0)

        context['plan_inicia'] = user.plan.isInicia()

        if user == None:
            return HttpResponseRedirect(reverse('pay_plans'))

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
        promotion.status = Active.objects.all().first()

        if promotion.commerce.user.plan.isInicia():
            promotion.background = None
            promotion.logo = None

        promotion.save(force_insert=True)

        extension = '/codeqr/%i/%i/' %(promotion.commerce.id,promotion.id)
        mensaje = get_template("codeqr_email_creation_program.html").render(
            Context({'name': promotion.commerce.user.get_first_name(), 'promotion_name': promotion.promotion, 'url': 'http://www.codipay.co' + extension, 'url_promotion': 'http://www.codipay.co'
+ reverse('codeqr_promotion')}))
        asunto = "Felicidades " + promotion.commerce.user.get_first_name() + ". ¡Tu programa fue procesado con exito!."
        #send_email(email=promotion.commerce.user.email, asunto=asunto, mensaje=mensaje)

        self.request.session['id_promotion'] = promotion.id
        return super(PromotionNewForm, self).form_valid(form)

    def get_success_url(self):
        return reverse('codeqr_promotion_preview')


def PromotionEditForm(request,id_commerce,id_promotion):
    promotion = Promotion.objects.get(commerce_id=id_commerce,id=id_promotion)
    if request.method == 'POST':
        form = PromotionForm(request.POST,request.FILES)
        if form.is_valid():
            promotion.commerce = form.cleaned_data['commerce']
            promotion.promotion = form.cleaned_data['promotion']
            promotion.description_promotion = form.cleaned_data['description_promotion']

            if not promotion.commerce.user.plan.isInicia():
                promotion.background = form.cleaned_data['background']
                promotion.logo = form.cleaned_data['logo']

            promotion.save()
            request.session['id_promotion'] = promotion.id

            return HttpResponseRedirect(reverse('codeqr_promotion_preview'))
    else:
        form = PromotionForm(instance=promotion)

    return render(request,'codeqr_promotion_new.html',{'form':form, 'exist_commerce':True,'edit':True,
                                                       'id_promotion': id_promotion, 'id_commerce':id_commerce,
                                                       'plan_inicia':promotion.commerce.user.plan.isInicia()})


def PromotionCouponForm(request,id_commerce,id_promotion):
    commerce = Commerce.objects.get(id=id_commerce)
    promotion = Promotion.objects.get(commerce=commerce,id=id_promotion)
    if promotion.status.isActive():
        if request.method == 'POST':
            form = CouponPromotiontForm(request.POST)
            if form.is_valid():
                coupon = form.save(commit=False)
                coup_aux = CouponPromotion.objects.filter(email=coupon.email)
                if len(coup_aux)==0 or coup_aux[0].status.isObtained():
                    if len(coup_aux)==0:
                        coupon.promotion = promotion
                        coupon.status = Obtained.objects.all().first()
                        coupon.save()
                        coupon.set_code()
                        coupon.save()
                    else:
                        coupon = coup_aux[0]
                    if commerce.user.plan.isInicia():
                        mensaje = get_template("codeqr_email_code_free.html").render(Context({'user_name':coupon.name, 'commerce_name': commerce.name_commerce, 'code': coupon.code}))
                    else:
                        mensaje = get_template("codeqr_email_code_premium.html").render(Context({'user_name':coupon.name, 'commerce_name': commerce.name_commerce, 'code': coupon.code}))
                    asunto = "Hola " + coupon.name + ". Gracias por registrarte."
                    send_email(email=coupon.email,asunto=asunto,mensaje=mensaje)

                    return render(request,'codeqr_coupon_obtained.html',{'promotion':promotion})
                else:
                    return render(request,'codeqr_coupon_used.html',{'promotion':promotion})
        else:
            form = CouponPromotiontForm()
        return render(request,'codeqr_coupon.html',{'form':form,'promotion':promotion})
    else:
        raise Http404

class PreviewPromotionView(TemplateView):
    template_name = 'codeqr_preview.html'

    def get_context_data(self, **kwargs):
        context = super(PreviewPromotionView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        id_promotion = self.request.session['id_promotion']
        promotion = Promotion.objects.get(id=id_promotion)

        id_commerce = promotion.commerce.id

        extension = '/codeqr/%i/%i/' %(id_commerce,id_promotion)
        context['url_obtained'] = '/codeqr/promotion/%i/%i/' % (id_commerce, id_promotion)
        context['url'] = extension
        context['url_complet'] = 'www.codipay.co' + extension
        context['id_commerce'] = id_commerce
        context['id_promotion'] = id_promotion

        return context

def PromotionCouponObtained(request,id_commerce,id_promotion):
    commerce = Commerce.objects.get(id=id_commerce)
    promotion = Promotion.objects.get(commerce=commerce,id=id_promotion)
    freeuser = promotion.commerce.user.plan.isInicia()
    url = 'http://www.codipay.co/codeqr/promotion/%s/%s/' % (id_commerce, id_promotion)
    return render(request, 'codeqr_coupon_obtained.html', {'promotion': promotion,'freeuser': freeuser,'url': url,'id_commerce':id_commerce,'id_promotion':id_promotion})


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

        context['coupons'] = coupons
        context['commerce'] = commerce
        context['promotion'] = promotion

        return context


class PromotionAllView(TemplateView):
    template_name = 'codeqr_promotion_all.html'

    def get_context_data(self, **kwargs):
        context = super(PromotionAllView, self).get_context_data(**kwargs)
        user = self.request.user
        context = variablesDashboard(context, user)

        # Code custom here
        commerce = Commerce.objects.filter(user=self.request.user)
        promotion = []
        for com in commerce:
            promotion+= Promotion.objects.filter(commerce=com)

        context['commerce'] = commerce
        context['promotions'] = promotion
        return context


def PromotionCouponCheck(request):
    coupon_check = False
    coupon_not_check = False
    coupon_used = False
    limit_coupon = False
    user = request.user
    context={}
    context = variablesDashboard(context,user)
    if request.method == 'POST':
        form = PromotionCouponCheckForm(request.POST)
        if form.is_valid():
            promotion = form.cleaned_data['promotion']
            code = form.cleaned_data['code']
            coupon = CouponPromotion.objects.filter(promotion=promotion,code=code)

            if len(coupon) > 0:
                coupon = coupon[0]
                if coupon.status.isObtained():
                    coupon.status = Used.objects.all().first()
                    coupon.save()
                    form = PromotionCouponCheckForm()
                    coupon_check = True
                else:
                    coupon_used = True
            else:
                coupon_not_check = True

            if user.plan.isInicia() or user.plan.isCrece():
                coupons = CouponPromotion.objects.filter(promotion=promotion, status=Used.objects.all().first())
                if user.plan.isInicia() and len(coupons)>50:
                    limit_coupon = True
                    promotion.status = LimitCustomer.objects.all().first()
                    promotion.save()
                if user.plan.isCrece() and len(coupons)>1000:
                    limit_coupon = True
                    promotion.status = LimitCustomer.objects.all().first()
                    promotion.save()
    else:
        form = PromotionCouponCheckForm()

    context['form']=form
    context['coupon_check'] = coupon_check
    context['coupon_not_check'] = coupon_not_check
    context['coupon_used'] = coupon_used
    context['limit_coupon'] = limit_coupon

    return render(request,'codeqr_client_check.html',context)


def CommerceDeleted(request):
    id_commerce = request.GET.get('id_commerce','')
    commerce = Commerce.objects.get(id=id_commerce)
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
            coupons_month += CouponPromotion.objects.filter(date__month=datetime.now().month)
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
