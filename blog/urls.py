from django.urls import path

from blog.views import Malumot1ListView, TekinListView, BonusListView, TaklifListView, ChegirmaListView

urlpatterns=[
    path('malumot/<int:pk>/', Malumot1ListView.as_view(), name="birinchi_page"),
    path('tekin/<int:pk>/', TekinListView.as_view(), name="ikkinchi_page"),
    path('tekin/<int:pk>/', TaklifListView.as_view(), name="uchinchi_page"),
    path('bonus/<int:pk>/', BonusListView.as_view(), name="totinchi_page"),
    path('chegirma/<int:pk>/', ChegirmaListView.as_view(), name="beshinchi_page"),
]