from django.urls import path 
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.login,name='login'),
    path('login',views.login,name='login'),
    path('logout',views.logout,name='logout'),
    path('index',views.index,name='index'),
    
    path('add_category',views.add_category,name='add_category'),
    path('view_category',views.view_category,name='view_category'),
    path('edit_category/<int:id>',views.edit_category,name='edit_category'),
	path('delete_category/<int:id>',views.delete_category,name='delete_category'),
    
    path('add_product',views.add_product,name='add_product'),
    path('view_product',views.view_product,name='view_product'),
    path('edit_product/<int:id>',views.edit_product,name='edit_product'),
    path('delete_product/<int:id>',views.delete_product,name='delete_product'),
    path('edit_image/<int:id>',views.edit_image,name='edit_image'),
	path('delete_image/<int:id>/<int:pid>',views.delete_image,name='delete_image'),
	
]

if settings.DEBUG:
    urlpatterns.extend(static(settings.STATIC_URL, document_root=settings.STATIC_ROOT))
    urlpatterns.extend(static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT))