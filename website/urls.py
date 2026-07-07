"""
URL configuration for website project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('website/', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('website/', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('website/blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from contactAbout.views import ContactUs, aboutUs
from home.views import functionalities, indexHome
from others.views import pricing


urlpatterns = [
    path('website/admin/', admin.site.urls),
    path('website/', indexHome, name='index_home'),
    path('', indexHome, name='index_home'),
    path('website/functionalities/', functionalities, name='functionalities'),
    path('website/pricing/', pricing, name='prices'),
    path('website/about-us/', aboutUs, name='about'),
    path('website/contact-us/', ContactUs, name='contact'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                        document_root=settings.MEDIA_ROOT)
