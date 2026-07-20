FROM python:3.14.2-slim

WORKDIR /src

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

COPY . .

RUN pip install --no-cache-dir --upgrade -r requirements.txt

CMD ["python3.14", "main.py"]