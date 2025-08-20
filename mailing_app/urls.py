from django.urls import path

from mailing_app.apps import MailingAppConfig
from mailing_app.views import (
    RecipientListView, RecipientCreateView, RecipientUpdateView, RecipientDeleteView,
    MailingListView, MailingCreateView, MailingUpdateView, MailingDeleteView, MailingDetailView, home, MessageListView,
    MessageCreateView, MessageUpdateView, MessageDeleteView,
)

app_name = MailingAppConfig.name

urlpatterns = [
    path('', home, name='home'),

    path('recipients/', RecipientListView.as_view(), name='recipient_list'),
    path('recipient/create/', RecipientCreateView.as_view(), name='recipient_create'),
    path('recipient/<int:pk>/edit/', RecipientUpdateView.as_view(), name='recipient_edit'),
    path('recipient/<int:pk>/delete/', RecipientDeleteView.as_view(), name='recipient_delete'),

    path('mailings/', MailingListView.as_view(), name='mailing_list'),
    path('mailing/create/', MailingCreateView.as_view(), name='mailing_create'),
    path('mailing/<int:pk>/', MailingDetailView.as_view(), name='mailing_detail'),
    path('mailing/<int:pk>/edit/', MailingUpdateView.as_view(), name='mailing_edit'),
    path('mailing/<int:pk>/delete/', MailingDeleteView.as_view(), name='mailing_delete'),

    path('messages/', MessageListView.as_view(), name='message_list'),
    path('message/create/', MessageCreateView.as_view(), name='message_form'),
    path('message/<int:pk>/edit/', MessageUpdateView.as_view(), name='message_edit'),
    path('message/<int:pk>/delete/', MessageDeleteView.as_view(), name='message_delete'),

]
