FROM python:3.13-slim-trixie

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

COPY LAB2/requirements.lock.txt ./
RUN pip install --no-cache-dir -r requirements.lock.txt

COPY LAB2/config ./config
COPY LAB2/tickets ./tickets
COPY LAB2/templates ./templates
COPY LAB2/static ./static
COPY LAB2/manage.py ./

EXPOSE 8007
CMD ["python", "manage.py", "runserver", "0.0.0.0:8007", "--noreload"]
