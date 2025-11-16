try:
    import pymysql  # type: ignore
    pymysql.install_as_MySQLdb()
except Exception:
    # If PyMySQL isn't available, continue; mysqlclient may be installed.
    pass