# tasks/api/views.py
from rest_framework import viewsets, permissions
from tasks.models import Todo, Tag
from .serializers import TodoSerializer

class TodoViewSet(viewsets.ModelViewSet):
    """
    Simple ModelViewSet for Todo.
    Only authenticated users can access; queryset is filtered to request.user.
    """
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # return todos only for the logged-in user
        return Todo.objects.filter(user=self.request.user).prefetch_related('tags')

    def perform_create(self, serializer):
        # handle creation: accept tag names via serializer.validated_data['tag_names']
        tag_names = serializer.validated_data.pop('tag_names', [])
        todo = serializer.save(user=self.request.user)
        for name in tag_names:
            tag_obj, _ = Tag.objects.get_or_create(name=name)
            todo.tags.add(tag_obj)

    def perform_update(self, serializer):
        tag_names = serializer.validated_data.pop('tag_names', None)
        todo = serializer.save()
        if tag_names is not None:
            # replace tags only if tag_names provided
            todo.tags.clear()
            for name in tag_names:
                tag_obj, _ = Tag.objects.get_or_create(name=name)
                todo.tags.add(tag_obj)
