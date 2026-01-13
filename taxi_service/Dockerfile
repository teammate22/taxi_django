FROM python:3.11-slim

# отключаем кеш и буферизацию
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# рабочая директория внутри контейнера
WORKDIR /app

# копируем зависимости
COPY requirements.txt .

# устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# копируем весь проект
COPY . .

# команда запуска
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
