# FOOTBALL HUB

Қазақ тіліндегі футбол жаңалықтар порталы. Жоба Django Templates, SQLite және Django Admin негізінде құрылған.

## Жергілікті іске қосу

```powershell
cd football_hub
..\.venv\Scripts\Activate.ps1
$env:DJANGO_DEBUG = 'True'
$env:DJANGO_SECRET_KEY = 'local-development-secret'
$env:DJANGO_ALLOWED_HOSTS = '127.0.0.1,localhost'
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/
Әкімші панелі: http://127.0.0.1:8000/admin/

Әкімші панелінде санаттар мен жаңалықтарды қосуға болады. Жаңалық тек `Жарияланды` белгісі қойылып, жарияланған күні көрсетілген кезде ғана көпшілікке көрінеді. Көпшілікке тіркелу және автор тіркеуі қарастырылмаған.

Өндірісте `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS` және `DJANGO_DB_PATH` мәндерін орта айнымалылары арқылы беріңіз. `DJANGO_SECURE_SSL_REDIRECT` және HSTS параметрлерін Nginx арқылы HTTPS іске қосылғаннан кейін қосыңыз. Docker және Nginx конфигурациясы келесі DevOps кезеңіне қалдырылды.

## Docker дайындығы

`Dockerfile` Django-ны Gunicorn арқылы `0.0.0.0:8000` портында іске қосуға, ал build кезінде `collectstatic` орындауға дайындалған. SQLite дерекқоры `/app/data/db.sqlite3`, жаңалық суреттері `/app/media` жолдарында сақталады; бұл екі каталог контейнерден тыс persistent volume ретінде берілуі керек.

`docker-compose.yml` тек Django/Gunicorn `web` сервисін іске қосады; Nginx әлі қосылған жоқ. Compose `/app/data` үшін қазіргі `db.sqlite3` файлын, `/app/media` үшін қазіргі media каталогын және `/app/staticfiles` үшін static файлдарды bind mount арқылы сақтайды. Келесі кезеңде Nginx `/static/` жолын `/app/staticfiles` және `/media/` жолын `/app/media` каталогтарына бағыттауы керек. Runtime деректері `.dockerignore` арқылы image-ке көшірілмейді, сондықтан Compose оларды host каталогтарынан сақтайды.
