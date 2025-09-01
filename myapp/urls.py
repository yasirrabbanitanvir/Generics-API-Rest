from django.urls import path
from .views import *
from .views import index, myappAPI, registrationAPI, ContactAPIView, PostCreateAPIView

urlpatterns = [
    path('', index, name='index'),
    path('first/', myappAPI, name='myapp-first'),
    path('registration/', registrationAPI, name='registration'),
    path('contact/', ContactAPIView.as_view(), name='registration'),
    path('post/', PostCreateAPIView.as_view(), name='post'),
    path('postlist/', POSTlistAPIView.as_view(), name='postlist'),
    # path('post/<int:id>/', POSTRetrieveAPIView.as_view(), name='post'),
    # path('post/<int:id>/', POSTUpdateAPIView.as_view(), name='post-update'),
    # path('post/<int:id>/', PostDeleteAPIView.as_view(), name='post-delete'),
    path('post/<int:id>/', POSTRetrieveAPIView.as_view(), name='post-CRUD'),
]