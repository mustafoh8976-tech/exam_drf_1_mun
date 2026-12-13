from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import *

@api_view(['POST'])
def profile_create_api_view(request):
    balance = request.data.get('balance')
    if not balance:
        return Response({'error':'вы не введите баланс'})
    profile = Profile.objects.create( balance=balance)
    return Response({'message':'профиль создан', 'profile':profile})


@api_view(['GET'])
def profile_show_api_view(request):
    user = request.user
    profile = Profile.objects.filter(user=user).first()
    if not profile:
        return Response({'error':'профиль не найден'})
    return Response({'profile':profile})



@api_view(['POST'])
def create_transact_api_view(request):
    title = request.data.get('title')
    ammount = request.data.get('ammount')
    type = request.data.get('type')
    if not title or not ammount or not type:
        return Response({'error':'вы не вели все данные'})
    if type not in ['Income','Expance']:
        return Response({'error':'вы не вели правильный тип'})
    transact = Transaction.objects.create(title=title, ammount=ammount, type=type)
    return Response({'message':'транзакция создана', 'transact':transact})



@api_view(['GET'])
def show_transact_api_view(request):
    serializer = TransactionSerializers(data = request.data)
    serializer.is_valid()
    user = User.objects.filter(user=request.user)
    return Response({'transaction':serializer.data})

     
@api_view(['DELETE'])
def delete_transact_api_view(request,id):
    transact = Transaction.objects.filter(id=id).first()
    transact.delete()
    return Response({'message':'транзакция удалена'})



    