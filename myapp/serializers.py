from rest_framework import serializers
from .models import Contact
from .models import BlogPost

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'subject', 'details']

class PostSerializer(serializers.ModelSerializer):

    class Meta:
        model=BlogPost
        fields = "__all__"

class PostDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model=BlogPost
        fields = "__all__"        