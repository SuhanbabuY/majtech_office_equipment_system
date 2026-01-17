from django.shortcuts import render
from django.conf import settings
import mysql.connector as sql

# Create your views here.
def index(request):
    
    db = settings.DATABASES['mysql']
    con = sql.connect(
    host=db['HOST'],
    user=db['USER'],
    password=db['PASSWORD'],
    database=db['NAME']
    )
    cursor = con.cursor(dictionary=True)

    cursor.execute("""
      SELECT 
        (SELECT COUNT(*) FROM tbl_categories) AS category,
        (SELECT COUNT(*) FROM tbl_equipment) AS equipment,
        (SELECT COUNT(*) FROM tbl_maintenance) AS maintenance,
        (SELECT SUM(cost) FROM tbl_maintenance) AS maintenance_cost;
    """)

    dashboard = cursor.fetchone()
    cursor.close()
    con.close()
    return render(request, 'dashboard/index.html', {'dashboard': dashboard})