from django.db import models

class Ticket(models.Model):
    class Priority(models.TextChoices):
        LOW = 'low', 'Низкий'
        NORMAL = 'normal', 'Обычный'
        HIGH = 'high', 'Высокий'

    class Status(models.TextChoices):
        NEW = 'new', 'Новая'
        IN_PROGRESS = 'in_progress', 'В работе'
        CLOSED = 'closed', 'Закрыта'

    title = models.CharField('Название заявки', max_length=160)
    equipment = models.CharField('Оборудование', max_length=120)
    description = models.TextField('Описание неисправности', max_length=3000)
    priority = models.CharField('Приоритет', max_length=10, choices=Priority.choices, default=Priority.NORMAL)
    status = models.CharField('Статус', max_length=16, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField('Создана', auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-pk']
        verbose_name = 'заявка'
        verbose_name_plural = 'заявки'
        constraints = [
            models.CheckConstraint(condition=models.Q(priority__in=['low', 'normal', 'high']), name='ticket_priority_valid'),
            models.CheckConstraint(condition=models.Q(status__in=['new', 'in_progress', 'closed']), name='ticket_status_valid'),
        ]

    def __str__(self):
        return f'#{self.pk} {self.title}'
