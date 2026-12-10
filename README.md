
```markdown
# Лабораторная работа №8 — Docker Compose

## Тема работы
Развёртывание многоконтейнерного приложения и настройка системы мониторинга с использованием Docker Compose.

## Цель работы
Изучить принципы работы Docker Compose, развернуть веб-приложение Flask + Redis со счётчиком посещений и настроить мониторинг доступности сервисов с использованием Prometheus, Grafana и Blackbox Exporter.

---

## 1. Архитектура проекта
В рамках лабораторной работы развёртываются два многоконтейнерных стека:
1. **Flask + Redis** — веб-приложение со счётчиком посещений.
2. **Prometheus + Grafana + Blackbox Exporter** — система мониторинга.

Для взаимодействия контейнеров используется общая Docker-сеть `lab08_network`.

## 2. Развёртывание Flask + Redis
Приложение Flask реализует счётчик посещений веб-страницы. Значение счётчика хранится в базе данных Redis и увеличивается при каждом обращении.

**Структура файлов:**
* `flask_app/app.py` — исходный код приложения.
* `flask_app/Dockerfile` — инструкция сборки Docker-образа.
* `flask_app/requirements.txt` — зависимости Python.
* `flask_app/compose.yaml` — конфигурация сервисов Flask и Redis.

Запуск приложения:
```bash
cd flask_app
sudo docker compose up -d --build
```

## 3. Развёртывание системы мониторинга
Для мониторинга используются три сервиса: Prometheus (сбор метрик), Grafana (визуализация) и Blackbox Exporter (проверка доступности).

Запуск системы мониторинга:
```bash
cd monitoring
sudo docker compose up -d
```

**Результат запуска контейнеров:**
<img width="974" height="168" alt="image" src="https://github.com/user-attachments/assets/c541519d-5bb9-4249-8a6f-b0363c98d0fe" />



## 4. Настройка Prometheus
Prometheus выполняет сбор метрик с настроенных источников. В конфигурации добавлены задания для сбора метрик с самого Prometheus, с приложения Flask (кастомная метрика `view_count`) и проверки через Blackbox.

Веб-интерфейс доступен по адресу: `http://localhost:9090`

Для проверки состояния источников используется раздел **Status -> Targets**.

<img width="974" height="311" alt="image" src="https://github.com/user-attachments/assets/1422d478-e121-423d-8f28-8f2493bfd60c" />
<img width="974" height="86" alt="image" src="https://github.com/user-attachments/assets/bff4b75d-18c3-492b-bf1c-0357cf2e6310" />


> *Все цели в статусе UP. Prometheus успешно собирает метрики.*

## 5. Настройка Blackbox Exporter
Blackbox Exporter используется для проверки доступности HTTP-сервисов. В конфигурации применяется модуль `http_2xx`.

Была настроена проверка трёх целей:
1. `http://web:5000/` — внутреннее приложение Flask.
2. `https://student.psu.ru` — внешний ресурс.
3. `https://etis.psu.ru` — внешний ресурс.

**Результаты проверки Blackbox Exporter:**
<img width="565" height="1106" alt="image" src="https://github.com/user-attachments/assets/f7359499-6b15-4287-89d6-8c75513253a5" />

> *Проверка внутреннего приложения проходит успешно (Success). Проверка `https://etis.psu.ru` показывает статус **Failure**, так как сам сайт в момент проверки недоступен (сервер не отвечает). Это демонстрирует, что система мониторинга корректно фиксирует сбои внешних ресурсов.*

## 6. Настройка Grafana
Grafana используется для визуализации метрик, полученных из Prometheus. В качестве источника данных используется `http://prometheus:9090`. 

Для отображения результатов используется дашборд **Blackbox Exporter (HTTP prober)** с идентификатором `13659`. Дашборд позволяет отслеживать доступность HTTP-сервисов, коды ответов и время выполнения запросов.

Веб-интерфейс доступен по адресу: `http://localhost:3000`

**Результаты мониторинга в Grafana:**
<img width="974" height="459" alt="image" src="https://github.com/user-attachments/assets/4578dd8e-0ff1-46f6-899e-f0914889c45a" />

> *На дашборде отображается сводная информация по всем проверяемым сервисам. Видно, что `http://web:5000/` и `https://student.psu.ru` доступны (статус UP, код 200), а `https://etis.psu.ru` недоступен (статус DOWN), что совпадает с результатами ручной проверки.*

## 7. Адреса сервисов

| Сервис | Адрес |
| :--- | :--- |
| Flask | http://localhost:8000 |
| Redis | redis:6379 (внутренняя сеть Docker) |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Blackbox Exporter | http://localhost:9115 |

## 8. Остановка сервисов
Из корневого каталога проекта:
```bash
sudo docker compose -f monitoring/compose.yaml down
sudo docker compose -f flask_app/compose.yaml down
```

## Вывод
В ходе лабораторной работы были изучены принципы развёртывания многоконтейнерных приложений с использованием Docker Compose. Было развернуто веб-приложение Flask + Redis, а также настроена система мониторинга на основе Prometheus, Grafana и Blackbox Exporter. Получены метрики доступности HTTP-сервисов и выполнена их визуализация в Grafana. Система успешно выявила недоступность внешнего ресурса `etis.psu.ru`, что подтверждает её работоспособность и эффективность.
```

---
