from django.contrib import admin
from django.urls import path, include
from users import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', user_views.index, name='index'),
    path('accounts/', include(('users.urls', 'accounts'), namespace='accounts')),
    path('accounts/', include('users.urls')),
    path('', include('guards.urls')),
    path('', include('clients.urls')),
    path('incidents/', include('incidents.urls')),
    path('billing/', include('billing.urls')),

    
]


from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
