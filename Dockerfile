FROM python:3.13-slim

WORKDIR /app
COPY app.py .

# The build passes in the commit ID, which the page shows as its version
ARG APP_VERSION=local
ENV APP_VERSION=$APP_VERSION PORT=8080

# Don't run as root
USER 1000

EXPOSE 8080
CMD ["python", "app.py"]
