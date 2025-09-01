from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from myapp.models import Contact
from rest_framework.views import APIView
from .serializers import *
from rest_framework.generics import CreateAPIView
from .models import BlogPost
from .serializers import PostSerializer
from rest_framework import status
from rest_framework.generics import ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateDestroyAPIView

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def myappAPI(request):
    if request.method == "POST":
        name = request.data['name']
        age = request.data['age']
        print(name, age)
        return Response({"name": name, "age": age})

    context = {
        'name': "Yasir",
        'University': "BUBT"
    }

    return Response(context)

def index(request):
    return render(request, 'index.html')

@api_view(['POST'])
def registrationAPI(request):
    if request.method == "POST":
        username = request.data['username']
        email = request.data['email']
        first_name = request.data['first_name']
        last_name = request.data['last_name']
        password1 = request.data['password1']
        password2 = request.data['password2']

        if password1 != password2:
            return Response({"error": "Passwords do not match"})

        if User.objects.filter(username=username).exists():
            return Response({"error": "A user with that username already exists"})

        user = User.objects.create_user(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password1  
        )
        user.save()

        return Response({"success": "User created successfully"})

class ContactAPIView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request, format=None):

        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
    
        # name = data['name']
        # email = data['email']
        # subject = data['subject']
        # phone = data['phone']
        # details = data['details']

        # contact = Contact(name=name, email=email, subject=subject, phone=phone, details=details)
        # contact.save()

        return Response({"success": "Successfully Saved"})
    
    def get(self, request, format=None):
        return Response({"success": "Successfully Saved from get"})
    
class PostCreateAPIView(CreateAPIView):
    permission_classes = [AllowAny]
    queryset = BlogPost.objects.all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        serializer = PostDetailsSerializer(instance, many=False)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

class POSTlistAPIView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = BlogPost.objects.all()
    serializer_class = PostDetailsSerializer

class POSTRetrieveAPIView(RetrieveAPIView):
    permission_classes = [AllowAny]
    queryset = BlogPost.objects.all()
    serializer_class = PostDetailsSerializer
    lookup_field='id'    

class POSTUpdateAPIView(UpdateAPIView):
    permission_classes = [AllowAny]
    queryset = BlogPost.objects.all()
    serializer_class = PostDetailsSerializer
    lookup_field='id'   

class PostDeleteAPIView(DestroyAPIView):
    permission_classes = [AllowAny]
    queryset = BlogPost.objects.all()
    serializer_class = PostDetailsSerializer
    lookup_field='id'   

class POSTRetrieveAPIView(RetrieveUpdateDestroyAPIView): 
    permission_classes = [AllowAny]
    queryset = BlogPost.objects.all()
    serializer_class = PostSerializer
    lookup_field = 'id'

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = PostDetailsSerializer(instance)
        return Response(serializer.data)

    def perform_update(self, serializer):
        return serializer.save(user=self.request.user)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        instance = self.perform_update(serializer)
        serializer=PostDetailsSerializer(instance)
        return Response(serializer.data)
    
    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save()