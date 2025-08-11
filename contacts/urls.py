from django.urls import path
from .views import (
    ContactListView, ContactDetailView, ContactCreateView, ContactUpdateView, ContactDeleteView,
    FeedbackView, SignupView
)

urlpatterns = [
    path('', ContactListView.as_view(), name='contact-list'),
    path('contact/<int:pk>/', ContactDetailView.as_view(), name='contact-detail'),
    path('contact/add/', ContactCreateView.as_view(), name='contact-add'),
    path('contact/<int:pk>/edit/', ContactUpdateView.as_view(), name='contact-edit'),
    path('contact/<int:pk>/delete/', ContactDeleteView.as_view(), name='contact-delete'),
    path('feedback/', FeedbackView.as_view(), name='feedback'),
    path('accounts/signup/', SignupView.as_view(), name='signup'),
]
