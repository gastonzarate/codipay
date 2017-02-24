from django.core.urlresolvers import reverse
from django.shortcuts import render

# Create your views here.
from django.views.generic import FormView
from django.views.generic import TemplateView

from blog.forms import SuscriptoForm


class BlogView(TemplateView):
    template_name = 'blog.html'

class AboutView(TemplateView):
    template_name = 'blog_about.html'

class PostAtraerView(FormView):
    template_name = 'blog_post_atraer.html'
    form_class = SuscriptoForm

    def get(self, request, **kwargs):
        context = super(PostAtraerView, self).get_context_data(**kwargs)
        return render(request, self.template_name, context)

    def form_valid(self, form):

        form.save()

        return super(PostAtraerView, self).form_valid(form)

    def get_success_url(self):
        return reverse('blog_post_atraer')
