from rest_framework.serializers import ModelSerializer
from .models import *
        
class ProfileSerializers(ModelSerializer):
    class Meta:
        fields = ['balance']
        read_only_fields = ['user']
        
        
class TransactionSerializers(ModelSerializer):
    class Meta:
        fields = ['title','ammount','type']
        read_only_fields = ['create_at','user']
        