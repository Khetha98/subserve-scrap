Django Web Server: The interface where you manage your scrapers and view the alerts.

Celery Beat: The "scheduler" that triggers scraping tasks at specific intervals (e.g., every 5 minutes).

Redis/RabbitMQ (Message Broker): The "waiting room" where tasks sit before being picked up.

Celery Workers: Independent Python processes that do the heavy lifting of scraping, analysis, and triggering notifications.