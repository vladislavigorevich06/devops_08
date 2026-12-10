# -*- coding: utf-8 -*-
import os
import socket
import redis
from flask import Flask, make_response

приложение = Flask(__name__)
кэш = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379
)

def get_hit_count():
    return int(кэш.получить("хиты") or 0) if hasattr(кэш, 'получить') else int(кэш.get("хиты") or 0)

def incr_hit_count():
    return кэш.увеличить("хиты") if hasattr(кэш, 'увеличить') else кэш.incr("хиты")

@приложение.маршрут("/")
def привет():
    количество = incr_hit_count()
    возврат(
        «Привет, мир! Меня видели {} раз. » 
        f"Меня зовут:{socket.gethostname()}\n"
    )

@приложение.маршрут("/metrics")
def метрика():
    metrics_text = (
        "# HELP view_count Flask-Redis-App visit counter\n"
        "# TYPE view_count counter\n"
        f'view_count{{service="Flask-Redis-App"}} {get_hit_count()}\n'
    )
    ответ = make_response(metrics_text, 200)
    ответ.заголовки["Тип контента"] = "text/plain; version=0.0.4"
    возврат ответ

@приложение.маршрут("/health")
def здоровье():
    кэш.пинг()
    возврат "OK\n", 200