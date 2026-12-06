FROM python:alpine3.24
WORKDIR /app
COPY ./requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
COPY ./src /app/src
EXPOSE 5000
CMD ["python", "/app/src/app.py"]