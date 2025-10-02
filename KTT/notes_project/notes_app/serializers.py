from rest_framework import serializers
from .models import Note
from taggit.serializers import (TagListSerializerField, TaggitSerializer)

class NoteSerializer(TaggitSerializer, serializers.ModelSerializer):
    tags = TagListSerializerField()

    class Meta:
        model = Note
        fields = ['id', 'title', 'text', 'created_at', 'updated_at', 'status', 'tags', 'author']
        read_only_fields = ['author']