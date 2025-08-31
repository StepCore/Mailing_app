from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404
from django.utils import timezone
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy

from mailing_app.utils import send_mailing
from mailing_app.models import Recipient, Message, Mailing
from mailing_app.forms import RecipientForm, MessageForm, MailingForm


def home(request):
    if request.user.is_authenticated:
        if request.user.groups.filter(name='moders').exists():
            total_mailings = Mailing.objects.all().count()
            active_mailings = Mailing.objects.filter(status='started').count()
            unique_clients = Recipient.objects.all().distinct().count()
        else:
            total_mailings = Mailing.objects.filter(owner=request.user).count()
            active_mailings = Mailing.objects.filter(owner=request.user, status='started').count()
            unique_clients = Recipient.objects.filter(owner=request.user).distinct().count()
    else:
        total_mailings = 0
        active_mailings = 0
        unique_clients = 0

    context = {
        'total_mailings': total_mailings,
        'active_mailings': active_mailings,
        'unique_clients': unique_clients,
    }
    return render(request, 'mailing/home.html', context)


class RecipientListView(ListView):
    model = Recipient
    template_name = 'mailing/recipient_list.html'

    def get_queryset(self):
        if self.request.user.groups.filter(name='moders').exists():
            return Recipient.objects.all()
        else:
            return Recipient.objects.filter(owner=self.request.user)


class RecipientCreateView(CreateView):
    model = Recipient
    form_class = RecipientForm
    template_name = 'mailing/recipient_form.html'
    success_url = reverse_lazy('mailing_app:recipient_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RecipientUpdateView(UpdateView):
    model = Recipient
    form_class = RecipientForm
    template_name = 'mailing/recipient_form.html'
    success_url = reverse_lazy('mailing_app:recipient_list')


class RecipientDeleteView(DeleteView):
    model = Recipient
    template_name = 'mailing/recipient_confirm_delete.html'
    success_url = reverse_lazy('mailing_app:recipient_list')


class MessageListView(ListView):
    model = Message
    template_name = 'mailing/message_list.html'

    def get_queryset(self):
        if self.request.user.groups.filter(name='moders').exists():
            return Message.objects.all()
        else:
            return Message.objects.filter(owner=self.request.user)


class MessageCreateView(CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing/message_form.html'
    success_url = reverse_lazy('mailing_app:message_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MessageUpdateView(UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing/message_form.html'
    success_url = reverse_lazy('mailing_app:message_list')


class MessageDeleteView(DeleteView):
    model = Message
    template_name = 'mailing/message_confirm_delete.html'
    success_url = reverse_lazy('mailing_app:message_list')


class MailingListView(ListView):
    model = Mailing
    template_name = 'mailing/mailing_list.html'
    context_object_name = 'mailings'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        mailings_qs = self.get_queryset()
        context['total_mailings'] = mailings_qs.count()
        context['active_mailings'] = mailings_qs.filter(status='started').count()
        context['unique_clients'] = Recipient.objects.filter(owner=self.request.user).distinct().count()

        context['has_mailings'] = mailings_qs.exists()
        return context

    def get_queryset(self):
        if self.request.user.groups.filter(name='moders').exists():
            return Mailing.objects.all()
        else:
            return Mailing.objects.filter(owner=self.request.user)


class MailingCreateView(CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailing/mailing_form.html'
    success_url = reverse_lazy('mailing_app:mailing_list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user

        if self.request.user.groups.filter(name='moders').exists():
            kwargs['all_recipients'] = Recipient.objects.all()
            kwargs['all_messages'] = Message.objects.all()
        else:
            kwargs['all_recipients'] = Recipient.objects.filter(owner=self.request.user)
            kwargs['all_messages'] = Message.objects.filter(owner=self.request.user)
        return kwargs

    def form_valid(self, form):
        form.instance.owner = self.request.user
        form.instance.status = "created"
        return super().form_valid(form)


class MailingUpdateView(UpdateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailing/mailing_form.html'
    success_url = reverse_lazy('mailing_app:mailing_list')


class MailingDeleteView(DeleteView):
    model = Mailing
    template_name = 'mailing/mailing_confirm_delete.html'
    success_url = reverse_lazy('mailing_app:mailing_list')


class MailingDetailView(DetailView):
    model = Mailing
    template_name = 'mailing/mailing_detail.html'
    context_object_name = 'mailing'

    def post(self, request):
        now = timezone.now()
        mailing = self.get_object()
        if mailing.status != 'started':
            mailing.status = 'started'
            mailing.save()

            # Отправляем рассылку
            send_mailing(mailing)

            # Добавляем сообщение об успешной отправке
            messages.success(request, 'Рассылка успешно запущена!')

            return redirect('mailing_app:mailing_detail', pk=mailing.pk)
