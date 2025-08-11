from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views.generic.edit import FormView
from django.contrib.auth.forms import UserCreationForm

from .models import Contact
from .forms import ContactForm, FeedbackForm

# Create your views here.

class ContactListView(LoginRequiredMixin, ListView):
    model = Contact
    template_name = 'contacts/contact_list.html'
    context_object_name = 'contacts'

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user).order_by('-created_at')

class ContactDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = Contact
    template_name = 'contacts/contact_detail.html'

    def test_func(self):
        obj = self.get_object()
        return self.request.user.is_superuser or obj.owner == self.request.user

class ContactCreateView(LoginRequiredMixin, CreateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/contact_form.html'
    success_url = reverse_lazy('contact-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        response = super().form_valid(form)
        admin_email = getattr(settings, 'ADMIN_EMAIL', '')
        if admin_email:
            try:
                send_mail(
                    subject=f"New contact added by {self.request.user.username}",
                    message=(
                        f"Name: {form.instance.name}\n"
                        f"Email: {form.instance.email}\n"
                        f"Phone: {form.instance.phone}\n"
                        f"Notes: {form.instance.notes}"
                    ),
                    from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', None),
                    recipient_list=[admin_email],
                    fail_silently=True,
                )
            except Exception:
                pass
        messages.success(self.request, 'Contact added successfully.')
        return response

class ContactUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/contact_form.html'
    success_url = reverse_lazy('contact-list')

    def test_func(self):
        obj = self.get_object()
        return self.request.user.is_superuser or obj.owner == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Contact updated successfully.')
        return super().form_valid(form)

class ContactDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Contact
    template_name = 'contacts/contact_confirm_delete.html'
    success_url = reverse_lazy('contact-list')

    def test_func(self):
        obj = self.get_object()
        return self.request.user.is_superuser or obj.owner == self.request.user

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Contact deleted successfully.')
        return super().delete(request, *args, **kwargs)

class FeedbackView(LoginRequiredMixin, FormView):
    template_name = 'contacts/feedback_form.html'
    form_class = FeedbackForm
    success_url = reverse_lazy('contact-list')

    def form_valid(self, form):
        admin_email = getattr(settings, 'ADMIN_EMAIL', '')
        if admin_email:
            send_mail(
                subject=form.cleaned_data['subject'],
                message=form.cleaned_data['message'],
                from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', None),
                recipient_list=[admin_email],
                fail_silently=True,
            )
        messages.success(self.request, 'Feedback sent to admin.')
        return super().form_valid(form)

class SignupView(FormView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Account created. Please log in.')
        return super().form_valid(form)
