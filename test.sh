#!/bin/bash

LOG_FILE="script.log"



log_message() {
  local level="$1" # INFO, WARN, ERROR
  local message="$2"
  local timestamp=$(date +"%Y-%m-%d %H:%M:%S")
  echo "[$timestamp] [$level] $message" >> $LOG_FILE
}


log_message "Проверка статуса сервера"

HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5051/health)

if [ "$HTTP_CODE" -ne 200 ]; then

    echo "Сервис недоступен! Перезапускаем контейнеры..."
    log_message "Сервис недоступен! Перезапускаем контейнеры"
    docker compose down
    docker compose up --build -d
    echo "Контейнеры перезапущены"
    log_message "Контейнеры перезапущены"
else
  echo "Status - 200"
  log_message "Status - 200"
fi
