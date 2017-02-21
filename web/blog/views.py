from django.shortcuts import render

# Create your views here.
from django.views.generic import TemplateView


class BlogView(TemplateView):
    template_name = 'blog.html'

class AboutView(TemplateView):
    template_name = 'blog_about.html'

class PostAtraerView(TemplateView):
    template_name = 'blog_post_atraer.html'
