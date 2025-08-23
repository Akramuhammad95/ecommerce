from rest_framework import serializers
from .models import User



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        #import all
        fields = '__all__'
        #or you can import specific fields
        # fields = ['id', 'username', 'email', 'phone', 'address']