
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from products.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Home,name='Home'),
    path('Add_Product/', Add_Product,name='Add_Product'),
    path('Product_List/', Product_List,name='Product_List'),
    path('Update_Product/<int:id>/', Update_Product,name='Update_Product'),
    path('Delete_List/<int:id>/', Delete_List,name='Delete_List'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
