from django.core.management.base import BaseCommand
from tickets.models import Ticket

class Command(BaseCommand):
    help = 'Добавляет учебные примеры заявок без удаления существующих данных.'

    def handle(self, *args, **options):
        rows = [
            ('Принтер не печатает', 'HP LaserJet, кабинет 214', 'Документы остаются в очереди печати. Проверить подключение и драйвер.', 'high', 'new'),
            ('Компьютер медленно загружается', 'ПК-014, учебная аудитория', 'Загрузка операционной системы занимает более пяти минут.', 'normal', 'in_progress'),
            ('Заменить кабель монитора', 'Монитор Dell, рабочее место 7', 'Изображение пропадает при движении кабеля HDMI.', 'low', 'closed'),
            ('Не работает сетевая розетка', 'Рабочее место 12', 'Нет подключения к локальной сети. Индикатор сетевой карты не горит.', 'high', 'in_progress'),
            ('Проверить охлаждение ноутбука', 'Lenovo ThinkPad, инв. 061', 'Вентилятор работает с повышенным шумом, корпус нагревается.', 'normal', 'new'),
        ]
        created = 0
        for title, equipment, description, priority, status in rows:
            if not Ticket.objects.filter(title=title, equipment=equipment).exists():
                Ticket.objects.create(title=title, equipment=equipment, description=description, priority=priority, status=status)
                created += 1
        self.stdout.write(self.style.SUCCESS(f'Добавлено учебных заявок: {created}. Всего: {Ticket.objects.count()}.'))
