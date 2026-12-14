# Лабораторная работа 6

Тихонов Д. И., ФИ61. Развёртывание приложения учёта заявок в k3s.

## Подготовка

Debian 13, четыре процессора, 4 ГБ памяти. Установка проверяет SHA-256 бинарников k3s и k9s и установочного скрипта. В качестве runtime используется containerd.

```sh
sudo bash install.sh
sudo bash deploy.sh
```

Для первого запуска нужны PostgreSQL и приватный `LAB5/.env` из предыдущей работы. `deploy.sh` создаёт Secret из этого файла, переносит снимок базы в PostgreSQL внутри Kubernetes и запускает приложение. Снимок хранится вне репозитория в `/var/lib/tihonov-lab6-private` с правами 600. Повторный запуск сохраняет заполненную базу, шаблоны и реквизиты Secret ЛР6.

## Ресурсы

- Узел `tihonov-node`, пространство имён `tihonov-lab6`.
- Поды Deployment `tihonov-web` и `tihonov-db`.
- `tihonov-db-pvc` хранит PostgreSQL, `tihonov-web-pvc` хранит журнал и HTML-шаблоны.
- PV используют отдельные каталоги `/opt/tihonov-lab6/database` и `/opt/tihonov-lab6/web`.
- Сервис приложения: NodePort `30006`, внутренний порт `8007`.

В Debian: http://10.0.2.15:30006/tickets/. С Windows через проброс ВМ: http://127.0.0.1:8019/tickets/.

## Просмотр

```sh
sudo bash show.sh
sudo bash view.sh
```

Используются ранее опубликованный образ `someclade/tap-service-desk:lab5` и официальный `postgres:17.12-trixie`.

[Отчёт](Отчет_ЛР6_Тихонов.docx)
