import multiprocessing
import os

# Socket binding
bind = os.getenv('GUNICORN_BIND', '0.0.0.0:8000')

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = 'sync'
worker_connections = 1000
timeout = 30
keepalive = 5

# Logging
accesslog = 'logs/gunicorn_access.log'
errorlog = 'logs/gunicorn_error.log'
loglevel = 'info'

# Process naming
proc_name = 'jobportal'

# Server mechanics
daemon = False
pidfile = None
umask = 0
user = None
group = None

# Server hooks
def on_starting(server):
    print('Gunicorn server is starting...')

def when_ready(server):
    print('Gunicorn server is ready. Spawning workers.')

def on_exit(server):
    print('Gunicorn server is shutting down.')

# SSL (if needed)
# keyfile = '/path/to/keyfile'
# certfile = '/path/to/certfile'
