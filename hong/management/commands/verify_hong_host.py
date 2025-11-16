from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = "Verify if 'hong_host' table exists and can be queried via ORM."

    def handle(self, *args, **options):
        # Ensure PyMySQL can be used as MySQLdb if available (Windows-friendly)
        try:
            import pymysql  # type: ignore
            pymysql.install_as_MySQLdb()
        except Exception:
            # If PyMySQL isn't present, continue; Django may have mysqlclient.
            pass

        self.stdout.write(f"DB ENGINE: {settings.DATABASES['default']['ENGINE']}")
        self.stdout.write(f"DB NAME: {settings.DATABASES['default'].get('NAME')}")

        try:
            from django.db import connection
            tables = connection.introspection.table_names()
            exists = 'hong_host' in tables
            self.stdout.write(f"hong_host exists: {exists}")

            if exists:
                from hong.models import Host
                count = Host.objects.count()
                self.stdout.write(f"Host count: {count}")
                sample = list(Host.objects.all()[:3].values('id', 'hostname', 'ip'))
                self.stdout.write(f"Sample (up to 3 rows): {sample}")
            else:
                self.stdout.write(
                    "Table 'hong_host' not found. Run 'python manage.py migrate' to create tables."
                )
        except Exception as e:
            from traceback import format_exc
            self.stderr.write("Error during verification: " + repr(e))
            self.stderr.write(format_exc())