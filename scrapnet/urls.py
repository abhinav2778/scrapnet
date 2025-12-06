"""
URL configuration for scrapnet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.loginn),
    path('login/', views.loginn),
    path('login_post/', views.login_post),
    
    # Admin
    path('admin_home/', views.admin_home),
    path('change_password/', views.admin_change_password),
    path('change_password_post/', views.admin_change_password_post),
    path('add_police/', views.add_police),
    path('view_police/', views.view_police),
    path('police_search/', views.police_search),
    path('edit_police/<int:id>/', views.edit_police),
    path('delete_police/<int:id>/', views.delete_police),
    path('add_rto/', views.add_rto),
    path('view_rto/', views.view_rto),
    path('rto_search/', views.rto_search),
    path('edit_rto/<int:id>/', views.edit_rto),
    path('delete_rto/<int:id>/', views.delete_rto),
    path('view_scrap_dealer/', views.view_scrap_dealer),
    path('approve/<int:did>/', views.approve),
    path('reject/<int:did>/', views.reject),
    path('view_aproved_scrapdealer/', views.view_aproved_scrapdealer),
    path('view_rejected_scrapdealer/', views.view_rejected_scrapdealer),
    
    # Police
    path('police_home/', views.police_home),
    path('police_change_password/', views.police_change_password),
    path('police_change_password_post/', views.police_change_password_post),
    path('police_view_profile/', views.police_view_profile),
    path('suspicious_activity/', views.suspicious_activity),
    path('suspicious_activity_post/', views.suspicious_activity_post),
    
    # RTO
    path('rto_home/', views.rto_home),
    path('rto_change_password/', views.rto_change_password),
    path('rto_change_password_post/', views.rto_change_password_post),
    path('rto_view_profile/', views.rto_view_profile),
    path('add_vehicle/', views.add_vehicle),
    path('view_add_vehicle/', views.view_add_vehicle),
    path('edit_vehicle/<int:id>/', views.edit_vehicle),
    path('edit_vehicle_post/', views.edit_vehicle_post),
    path('delete_vehicle/<int:id>/', views.delete_vehicle),
    path('vehicle_search/', views.vehicle_search),
    path('certificate_rto/<int:vid>/<int:reqida>/', views.certificate_rto),
    path('view_certificate_rto/', views.view_certificate_rto),

    # Scrap Dealer
    path('scrapdealer_home/', views.scrapdealer_home),
    path('form_scrap_dealer/', views.form_scrap_dealer),
    path('view_profile/', views.view_profile),
    path('edit_profile/', views.edit_profile),
    
    # API / User / Prediction
    path('prediction/', views.prediction),
    path('damageprediction/', views.damageprediction),
    path('and_user_login/', views.and_user_login),
    path('user_view_profile/', views.user_view_profile),
    # ... add other JSON response paths as needed
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)