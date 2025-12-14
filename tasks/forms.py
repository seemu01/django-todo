# tasks/forms.py

from django import forms
from .models import Todo, Tag

class TodoForm(forms.ModelForm):
    """
    Form for creating/editing a Todo.
    Uses ModelForm to automatically map model fields to form fields.
    """

    # allow comma-separated tag names in a helper field (not persisted directly)
    tags_field = forms.CharField(required=False, help_text='Comma-separated tags', max_length=200)

    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed', 'priority', 'due_date']
        widgets = {
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        # optionally accept an instance and prefill tags_field
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['tags_field'].initial = ','.join([t.name for t in self.instance.tags.all()])

    def save(self, commit=True, user=None):
        """
        Override save to handle tags from tags_field and attach to the todo instance.
        If user is provided, set the todo.user.
        """
        todo = super().save(commit=False)
        if user and not todo.pk:
            # assign owner on creation
            todo.user = user
        if commit:
            todo.save()
            # process tags_field into Tag objects
            tags_text = self.cleaned_data.get('tags_field', '')
            tag_names = [t.strip() for t in tags_text.split(',') if t.strip()]
            # clear existing tags and add new ones
            todo.tags.clear()
            for name in tag_names:
                tag_obj, _ = Tag.objects.get_or_create(name=name)
                todo.tags.add(tag_obj)
        return todo
