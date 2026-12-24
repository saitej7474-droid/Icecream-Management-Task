
from django.urls import path
from shop.views import icecream_select,icecream_creation,icecream_updation,icecream_deletion


urlpatterns = [
    path('icecreams/', icecream_select, name='icecream_shop'),
    path('icecreams/<int:id>/', icecream_select),
    path('create/', icecream_creation, name='icecream_create'),
    path('update/<int:id>/', icecream_updation, name='icecream_update'),
    path('delete/<int:id>/', icecream_deletion, name='icecream_delete'),
]

