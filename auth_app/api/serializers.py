from rest_framework import serializers
from ..models import User


class RegistrationSerializer(serializers.ModelSerializer):
    """Serializes user registration request data to python applicable data. Validates request data and creates user with validated data."""

    confirmed_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'confirmed_password', 'email']
        extra_kwargs = {
            'password': {
                'write_only': True
            },
            'email': {
                'required': True
            }
        }

    def validate(self, attrs):
        """Validates congruency of entered passwords and availabilty of both entered username and entered email."""
        if attrs['password'] != attrs['confirmed_password']:
            raise serializers.ValidationError(
                {'password': 'Passwords do not match.'})
        if User.objects.filter(username__iexact=attrs['username']).exists():
            raise serializers.ValidationError(
                {'username': 'Username is already used.'})
        if User.objects.filter(email__iexact=attrs['email']).exists():
            raise serializers.ValidationError(
                {'email': 'Email is already used.'})
        return attrs

    def create(self, validated_data):
        """Creates new user with validated registration data."""
        validated_data.pop('confirmed_password')
        user = User.objects.create_user(
            username=validated_data['username'], password=validated_data['password'], email=validated_data['email'])
        return user
