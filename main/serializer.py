from rest_framework import serializers
from .models import Student, Book, Blog, Car, Tutor


class StudentSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    fullname = serializers.CharField(max_length=100)
    year = serializers.IntegerField()
    phone = serializers.CharField(max_length=100)
    is_active = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        fullname = attrs.get('fullname')
        year = attrs.get('year')
        phone = attrs.get('phone')

        if len(fullname) < 5:
            raise serializers.ValidationError("Your fullname is too short !!!")

        # year — это число
        if year < 2010:
            raise serializers.ValidationError("Year is too old !!!")

        if len(phone) < 6:
            raise serializers.ValidationError("Your phone is too short !!!")

        return attrs

    def create(self, validated_data):
        return Student.objects.create(**validated_data)


class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=100)
    desc = serializers.CharField()
    price = serializers.IntegerField()
    author = serializers.CharField(max_length=100)
    is_active = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        if len(attrs['title']) < 5:
            raise serializers.ValidationError("Your title too short !!!")
        if len(attrs['desc']) < 5:
            raise serializers.ValidationError("Your desc too short !!!")
        if len(attrs['author']) < 5:
            raise serializers.ValidationError("Your author too short !!!")
        return attrs

    def create(self, validated_data):
        return Book.objects.create(**validated_data)


class BlogSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=100)
    desc = serializers.CharField()
    author = serializers.CharField(max_length=100)
    is_active = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        if len(attrs['title']) < 5:
            raise serializers.ValidationError("Your title too short !!!")
        if len(attrs['desc']) < 5:
            raise serializers.ValidationError("Your desc too short !!!")
        if len(attrs['author']) < 5:
            raise serializers.ValidationError("Your author too short !!!")
        return attrs

    def create(self, validated_data):
        return Blog.objects.create(**validated_data)


class CarSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    desc = serializers.CharField()
    price = serializers.IntegerField()
    year = serializers.IntegerField()
    is_active = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        if len(attrs['name']) < 5:
            raise serializers.ValidationError("Your name too short !!!")
        if len(attrs['desc']) < 5:
            raise serializers.ValidationError("Your desc too short !!!")
        return attrs

    def create(self, validated_data):
        return Car.objects.create(**validated_data)


class TutorSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    desc = serializers.CharField()
    price = serializers.IntegerField()
    location = serializers.CharField(max_length=555)
    education = serializers.CharField(max_length=123)
    age_limit = serializers.IntegerField()
    is_active = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        if len(attrs['name']) < 5:
            raise serializers.ValidationError("Your name too short !!!")
        if len(attrs['desc']) < 5:
            raise serializers.ValidationError("Your desc too short !!!")
        return attrs

    def create(self, validated_data):
        return Tutor.objects.create(**validated_data)
