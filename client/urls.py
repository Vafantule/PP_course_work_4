from django.urls import path

from .views import (AttemptDeleteView, AttemptDetailView, AttemptListView, MailingCreateView, MailingDeleteView,
                    MailingListView, MailingSendView, MailingStatsView, MailingUpdateView, MessageCreateView,
                    MessageDeleteView, MessageListView, MessageUpdateView, RecipientCreateView, RecipientDeleteView,
                    RecipientListView, RecipientUpdateView, index, mailing_report)

app_name = "client"


urlpatterns = [
    path("", index, name="index"),

    # Получатели рассылки
    path("recipients/", RecipientListView.as_view(), name="recipients_list"),
    path("recipients/create/", RecipientCreateView.as_view(), name="recipient_create"),
    path("recipients/<int:pk>/update/", RecipientUpdateView.as_view(), name="recipient_update"),
    path("recipients/<int:pk>/delete/", RecipientDeleteView.as_view(), name="recipient_delete"),

    # Сообщения
    path("messages/", MessageListView.as_view(), name="messages_list"),
    path("messages/create/", MessageCreateView.as_view(), name="message_create"),
    path("messages/<int:pk>/update/", MessageUpdateView.as_view(), name="message_update"),
    path("messages/<int:pk>/delete/", MessageDeleteView.as_view(), name="message_delete"),

    # Рассылки
    path("mailings/", MailingListView.as_view(), name="mailings_list"),
    path("mailings/create/", MailingCreateView.as_view(), name="mailing_create"),
    path("mailings/<int:pk>/update/", MailingUpdateView.as_view(), name="mailing_update"),
    path("mailings/<int:pk>/delete/", MailingDeleteView.as_view(), name="mailing_delete"),
    path("mailings/<int:pk>/send/", MailingSendView.as_view(), name="mailing_send"),
    path("mailings/<int:pk>/stats/", MailingStatsView.as_view(), name="mailing_stats"),
    path('mailing_report/', mailing_report, name='mailing_report'),

    # Попытки рассылок
    path("attempts/", AttemptListView.as_view(), name="attempts_list"),
    path("attempts/<int:pk>/", AttemptDetailView.as_view(), name="attempt_detail"),
    path("attempts/<int:pk>/delete/", AttemptDeleteView.as_view(), name="attempt_delete"),
]
