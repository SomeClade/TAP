# Лабораторная работа 2

Информационная система учёта заявок на обслуживание компьютерной техники.
Тихонов Д. И., группа 61/2, вариант 14.

Реализованы две функции: создание заявки и просмотр списка с поиском, фильтром статуса и пагинацией. Длинное описание раскрывается прямо в строке списка. Статус новой заявки — «Новая»; в публичной форме он не редактируется.

## Проверенная среда

Debian 13, Python 3.13.5, Django 5.2.20, PostgreSQL 17.12, psycopg 3.3.10.
Фиксированные Python-зависимости находятся в requirements.lock.txt; допустимые ветки зависимостей — в requirements.txt. Внешние JavaScript-библиотеки и API не используются.

## Установка в Debian

Из корня репозитория перейдите в LAB2. Если проект получен архивом, сначала распакуйте его в отдельный каталог.

~~~sh
sudo apt-get update
sudo apt-get install -y postgresql-17 python3-venv python3-pip git
cd LAB2
chmod +x scripts/*.sh
./scripts/setup_env.sh
~~~

Скрипт создаёт рядом с LAB2 среду с уникальным именем tihonov_service_desk_env и устанавливает зафиксированные зависимости.

## База данных и настройки

Откройте psql от администратора PostgreSQL:

~~~sh
sudo -u postgres psql
~~~

Создайте роль с собственным паролем и рабочую базу:

~~~sql
CREATE ROLE tihonov_lab2 LOGIN PASSWORD 'ваш_пароль' NOSUPERUSER NOCREATEDB NOCREATEROLE;
CREATE DATABASE tihonov_service_desk OWNER tihonov_lab2;
\q
~~~

В pg_hba.conf должен быть разрешен вход этой роли по TCP с 127.0.0.1 через scram-sha-256. В стандартной установке Debian такое правило уже действует для локальных TCP-подключений. PostgreSQL должен прослушивать порт 5432.

~~~sh
cp .env.example .env
chmod 600 .env
../tihonov_service_desk_env/bin/python -c "import secrets; print(secrets.token_urlsafe(48))"
~~~

Запишите полученное значение в DJANGO_SECRET_KEY, а пароль созданной роли — в DB_PASSWORD. Остальные имена в .env.example соответствуют SQL выше. Скрипт scripts/manage.sh читает .env, экспортирует значения и запускает manage.py в среде проекта. Django сам файл .env не загружает.

## Миграции и запуск

~~~sh
./scripts/manage.sh migrate
./scripts/manage.sh load_demo
./scripts/run.sh
~~~

Откройте http://127.0.0.1:8000/tickets/ внутри ВМ. Загрузчик добавляет пять учебных записей, сохраняет существующие заявки и допускает повторный запуск. Сетевой сервер разработки слушает 8000. При NAT можно направить порт хоста 127.0.0.1:8014 на порт 8000 гостевой ОС; в проверенной ВМ это правило называется lab2web. Тогда с хоста открывается http://127.0.0.1:8014/tickets/.

Для завершения запущенного в текущем терминале сервера используйте Ctrl+C. Данные останутся в PostgreSQL.

## Проверки

~~~sh
./scripts/manage.sh check
./scripts/diagnostics.sh
./scripts/show_database.sh
~~~


## Состав проекта

- config — настройки, маршруты проекта и WSGI.
- tickets — модель, формы, представления и начальная миграция.
- templates/tickets и static/tickets — интерфейс.
- scripts — установка среды, запуск, диагностика и просмотр базы.
- SPECIFICATION.md — требования к ИС.
- report — отчёт и снимки выполнения.

.env, пароли, виртуальная среда и журналы исключены из Git.
