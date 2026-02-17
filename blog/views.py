from django.shortcuts import render
from rest_framework.generics import ListAPIView

from blog.models import Malumot1, Tekin, Taklif, Bonus, Chegirma
from blog.serializers import Malumot1Serializer, TekinSerializer, TaklifSerializer, ChegirmaSerializer


class Malumot1ListView(ListAPIView):
    queryset = Malumot1.objects.all()
    serializer_class = Malumot1Serializer


class TekinListView(ListAPIView):
    queryset = Tekin.objects.all()
    serializer_class = TekinSerializer

class TaklifListView(ListAPIView):
    queryset = Taklif.objects.all()
    serializer_class = TaklifSerializer

class BonusListView(ListAPIView):
    queryset = Bonus.objects.all()
    serializer_class = TaklifSerializer

class ChegirmaListView(ListAPIView):
    queryset = Chegirma.objects.all()
    serializer_class = ChegirmaSerializer