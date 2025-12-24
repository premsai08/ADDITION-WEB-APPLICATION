# addition_learning/asgi.py
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'addition_learning.settings')

application = get_asgi_application()
