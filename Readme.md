# Create one file for your project and install env
python --version
python -m venv .venv

# after install env install this commend for python install

python -m pip install --upgrade pip
pip install django

# install django rest framework for build api

pip install djangorestframework

# install postgresql and SQl alchemey and pytandic & additional dotenve file install:

pip install "psycopg[binary]"
pip install sqlalchemy
pip install pydantic
pip install python-dotenv

# Create your Django project

django-admin startproject SimpleCRUD . ( this . mention same name if don't put this . two same create like main folder and sub folder for same name create agum)

# Now create an application:

python manage.py startapp api

# after your main SimpleCRUD seetings.py regiester you above app like this

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

     'rest_framework',
    'api',
]

# after above this after postgresql install and pgadmin also create database and seeting.py this above one put in databases podanum 



DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'simpleCRUD',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# after run this two commend and runserver :
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py runserver


# after createsuper user 
python manage.py createsuperuser

# password was not working run this below commend 

python manage.py shell
from django.contrib.auth.models import User
User.objects.all().values('username', 'is_superuser', 'is_staff')

User.objects.create_superuser(
    username='admin',
    email='admin123@gmail.com',
    password='Admin@12345'
)

# like this after  run this below commend 

python .manage.py runserver 

django lanuch page show after http://127.0.0.1:8000/admin/ you should see


# after create a api folder post update update by id and delete api make 

# Swagger API documentation setup

## 1. Install drf-spectacular

Run this command in the activated virtual environment from the project folder:

```powershell
python -m pip install drf-spectacular
```

## 2. Register drf-spectacular in settings.py

Add `drf_spectacular` to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # Keep the existing Django and project apps.
    'rest_framework',
    'api',
    'drf_spectacular',
]
```

Configure Django REST Framework to use the drf-spectacular schema generator.
Add this to `settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'SimpleCRUD API',
    'DESCRIPTION': 'API for managing students',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
}
```

## 3. Add the Swagger URLs

In the project `SimpleCRUD/urls.py`, import the Swagger views:

```python
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
```

Add these routes to the existing `urlpatterns`. Keep the existing admin and API
routes:

```python
path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
```

## 4. Start the development server

From the folder containing `manage.py`, run:

```powershell
python manage.py runserver
```

Open Swagger UI at <http://127.0.0.1:8000/api/docs/>. The OpenAPI schema is
available at <http://127.0.0.1:8000/api/schema/>.

## 5. Try the student API

In Swagger UI, expand `students`, choose `POST /api/students/`, click **Try it
out**, enter a student object, then click **Execute**:

```json
{
  "name": "Alex Smith",
  "email": "alex@example.com",
  "age": 21,
  "department": "IT",
  "phone": "5551234567"
}
```

The request needs a working database connection. Use a unique email for each
student because the email field is unique.

### Separate student CRUD endpoints

Each operation has its own endpoint. The API accepts only the operation shown
for each URL:

| Operation | Method | URL | Success status |
| --- | --- | --- | --- |
| List students | GET | `/api/students/` | 200 |
| Create a student | POST | `/api/students/create/` | 201 |
| Get a student by ID | GET | `/api/students/<id>/` | 200 |
| Replace a student | PUT | `/api/students/<id>/put/` | 200 |
| Update selected fields | PATCH | `/api/students/<id>/patch/` | 200 |
| Delete a student | DELETE | `/api/students/<id>/delete/` | 200 |

POST and PUT use the student fields `name`, `email`, `age`, `department`, and
`phone`. PATCH accepts only the fields to change. The response also includes
the read-only `id` and `created_at` fields. Successful responses include the
HTTP status, a success message, and the result in `data`. DELETE returns the
status and message without `data`.

