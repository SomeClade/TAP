# Лабораторная работа 4

Приложение учёта заявок из ЛР2 в Docker. Тихонов Д. И., ФИ61, вариант 14.

Отчёт: [Отчет_ЛР4_Тихонов_вариант14.docx](Отчет_ЛР4_Тихонов_вариант14.docx).

## Сборка и публикация

Из корня репозитория:

```sh
sudo docker build -f LAB4/Dockerfile -t someclade/tap-service-desk:lab4 .
sudo docker login
sudo docker push someclade/tap-service-desk:lab4
```

## Запуск образа Docker Hub

Используется PostgreSQL из ЛР2 в Debian-ВМ. Контейнер подключается к ней через `network_mode: host`. Сервер приложения слушает порт 8007.

```sh
cd LAB4
cp .env.example .env
chmod 600 .env
```

В `.env` задайте `DJANGO_SECRET_KEY` и пароль роли `tihonov_lab2` в `DB_PASSWORD`. Остальные параметры соответствуют базе из ЛР2. Файл `.env` остаётся локальным.

```sh
sudo docker compose pull
sudo docker compose up -d
sudo docker compose ps
```

В Debian откройте http://127.0.0.1:8007/tickets/. В учебной ВМ настроен доступ с Windows: http://127.0.0.1:8017/tickets/.

Образ: https://hub.docker.com/r/someclade/tap-service-desk

Для остановки:

```sh
sudo docker compose down
```
