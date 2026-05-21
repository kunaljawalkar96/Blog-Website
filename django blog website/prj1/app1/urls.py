from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.user_login, name='login'),
    path('home/',views.home,name='home'),
    path('create/',views.create,name='create'),
    path('post/<int:id>/',views.details, name='details'),
    path('update/<int:id>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('search/',views.search,name='search'),
    path('register/',views.register,name='register'),
    path('logout',views.user_logout,name='user_logout'),
    path('forgot/',views.forget_password,name='forgot')
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)