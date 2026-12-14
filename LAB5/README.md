# Лабораторная работа 5

Тихонов Д. И., ФИ61. HTTP-журнал, монтирование каталогов и сеть Docker.

Отчёт: [Отчет_ЛР5_Тихонов.docx](Отчет_ЛР5_Тихонов.docx).

## Сборка и публикация

Из каталога LAB5:

```sh
sudo docker build -t someclade/tap-service-desk:lab5 .
sudo docker login
sudo docker push someclade/tap-service-desk:lab5
```

## Запуск в Debian

Используется база PostgreSQL из ЛР2. Подготовьте `.env`, указав ключ Django и пароль роли `tihonov_lab2`:

```sh
cp .env.example .env
chmod 600 .env
sudo docker compose pull
sudo bash setup-host.sh
sudo docker compose up -d
```

`setup-host.sh` создаёт сеть и том через Compose, разрешает доступ к существующей базе только роли `tihonov_lab2` из сети `10.20.14.0/24` и добавляет PostgreSQL адрес `10.20.14.1`. Перед изменением сохраняет копии конфигурации с суффиксом `.tap-lr5.bak`.

Приложение: http://127.0.0.1:8008/tickets/ в Debian; http://127.0.0.1:8018/tickets/ с Windows через настроенный проброс ВМ.

## Данные

- `HTTP_LOG_DIR=/app/logs`, `HTTP_LOG_FILE=/app/logs/access.log` задаются в Compose. Журнал содержит время, IP клиента и запрос.
- `./logs` подключён как bind в `/app/logs`.
- `templates` подключён как Docker volume в `/app/templates`. Пустой том заполняется HTML-шаблонами из образа; исходные файлы находятся в `templates/tickets`.
- Сеть `Tihonov`: `10.20.14.0/24`, шлюз `10.20.14.1`.

Образ: https://hub.docker.com/r/someclade/tap-service-desk

Временная остановка:

```sh
sudo docker compose stop
```
