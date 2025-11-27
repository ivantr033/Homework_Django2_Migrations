from django.views.generic import ListView

from .models import Student


class StudentsView(ListView):
    model = Student
    template_name = 'students_list.html'
    context_object_name = 'students'

    def get_queryset(self):
        return Student.objects.prefetch_related('teachers').all().order_by('group')