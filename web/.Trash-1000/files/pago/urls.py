from django.conf.urls import patterns, url, include

urlpatterns = [
    url(r"^payments/", include("pinax.stripe.urls")),
]

