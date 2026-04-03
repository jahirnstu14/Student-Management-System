from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from .models import Student
from .forms import StudentForm


class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q', '').strip()
        course = self.request.GET.get('course', '').strip()

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(email__icontains=query) |
                Q(course__icontains=query)
            )
        if course:
            queryset = queryset.filter(course=course)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['selected_course'] = self.request.GET.get('course', '')
        context['total_students'] = Student.objects.count()

        from .models import COURSE_CHOICES
        context['course_choices'] = COURSE_CHOICES
        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'


class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student-list')
    success_message = "🎉 Student '%(name)s' was registered successfully!"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = 'Register New Student'
        context['btn_label'] = 'Register Student'
        context['page_title'] = 'Add Student'
        return context

    def form_invalid(self, form):
        messages.error(self.request, "❌ Registration failed. Please fix the errors below.")
        return super().form_invalid(form)


class StudentUpdateView(SuccessMessageMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student-list')
    success_message = "✅ Student '%(name)s' was updated successfully!"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = f"Update: {self.object.name}"
        context['btn_label'] = 'Save Changes'
        context['page_title'] = 'Edit Student'
        context['is_update'] = True
        return context

    def form_invalid(self, form):
        messages.error(self.request, "❌ Update failed. Please fix the errors below.")
        return super().form_invalid(form)


class StudentDeleteView(SuccessMessageMixin, DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student-list')
    context_object_name = 'student'

    def form_valid(self, form):
        name = self.object.name
        messages.success(self.request, f"🗑️ Student '{name}' has been deleted successfully.")
        return super().form_valid(form)
