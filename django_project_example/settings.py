INSTALLED_APPS = [
    # ... tes apps ...
    "django_dramatiq",
]

# Broker pour Dramatiq (ex: Redis)
DRAMATIQ_BROKER = {
    "BROKER": "dramatiq.brokers.redis.RedisBroker",
    "OPTIONS": {
        "host": "redis://localhost:6379",
    },
}

MIDDLEWARE = [
    # ... tes middlewares ...
]

# Optionnel : config Django Ninja, logs etc.