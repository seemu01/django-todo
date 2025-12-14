# tasks/api/serializers.py
from rest_framework import serializers
from tasks.models import Todo, Tag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name')

class TodoSerializer(serializers.ModelSerializer):
    # read-only nested representation for tags
    tags = TagSerializer(many=True, read_only=True)

    # write-only field to accept list of tag names when creating/updating
    tag_names = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Todo
        fields = (
            'id', 'title', 'description', 'completed', 'priority',
            'due_date', 'tags', 'tag_names', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')
