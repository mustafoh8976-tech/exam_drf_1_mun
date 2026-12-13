from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate

@api_view(['POST'])
def register_api_view(request):
    username = request.data.get('username')
    password1 = request.data.get('password1')
    password2 = request.data.get('password2')
    
    if not username or not password1:
        return Response({'error':'вы не вили пароль или имя'})
    if password1!=password2:
        return Response({'error':'у вас не совпадает пароль пожверждения'})
    user = User.objects.filter(request,username=username).exclude()
    
    if not user:
        return Response({'error':'такой пользователь не найден'})
    
    user = User.objects.create_user(request,username=username, password=password1)
    return Response({'message':'пользователь создан'})

@api_view(['POST'])
def login_api_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({'error':'вы не вили пароль или имя'})
    
    if not User.objects.filter(request, username=username):
        return Response({'error':'такой пользователь уже существует'})
    
    user = authenticate(request, username=username, password=password)
    
    if user is None:
        return Response({'error':'user не создан'})
    login(request,user)
    return Response({'message':'вы успешно вошли в аккаунт'})

@api_view(['POST'])
def logout_api_view(request):
    logout(request)
    return Response({'message':'вы успешно вышли с аккаунта'})




# @api_view(['PATCH'])
# def change_password_api_view(request):
#     old_password = request.data.get('old_password')
#     new_password = request.data.get('new_password')
    
#     if old_password == new_password: