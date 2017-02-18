from django.db import models

# plantilla1
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxZThvdGdPWjdRZGc
# plantilla2
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxdTlSSy1EUWpBQm8
# plantilla3
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxQ3p1YVFkNzFKUms
# plantilla4
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxOXRJc042aWlhM0E
# plantilla5
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxTWo5cW5TbmZHUlE
# plantilla6
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxYzMwbkx0aUZ1dG8
# plantilla7
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxekg0S1JDejVPMGs
# plantilla8
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxWThVWVRYMjdpU0E
# plantilla9
# https://drive.google.com/uc?export=view&id=0B6JU3-CWxKWxaXlvNG1sTGdGVFU


class LandingPageBase(models.Model):
    nombre = models.CharField(max_length=254)
    foto_url = models.URLField()

    def get_url_foto(self):
        return self.foto_url


class LandingPage(models.Model):
    nombre = models.CharField(max_length=254)
    dominio = models.CharField(max_length=30)
    landing_page_base = models.ForeignKey(LandingPageBase)




