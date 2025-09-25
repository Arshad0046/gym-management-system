import os
import sys

# Add your project directory to the Python path
path = '/home/Arshad0046/gym-management-system'
if path not in sys.path:
    sys.path.append(path)

# Set the Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'azwafitness.settings'

# Get the Django WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()