from rest_framework import serializers

from blog.models import Malumot1, Tekin, Taklif, Bonus, Chegirma


class Malumot1Serializer(serializers.ModelSerializer):
    class Meta:
        model=Malumot1
        fields='__all__'

class TekinSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tekin
        fields = '__all__'

class TaklifSerializer(serializers.ModelSerializer):
    class Meta:
        model = Taklif
        fields = '__all__'

class BonusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bonus
        fields = '__all__'

class ChegirmaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chegirma
        fields = '__all__'