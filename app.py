from flask import Flask, render_template, request
from db_my_connection.db_connection_lib import my_conn, my_select_query, my_insert_query
from dotenv import load_dotenv
import os
import logging
from datetime import datetime

#로그레벨 설정(DEBUG, INFO, WARNING, ERROR, CRITICAL 여러단계가 존재함)
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s - %(message)s')
# .env파일 로드
load_dotenv()
#db connection information
db_config = {
    'host' : os.getenv('DB_host'),
    'user' : os.getenv('DB_user'),
    'password' : os.getenv('DB_password'),
    'database' : os.getenv('DB_name'),
    'port' : int(os.getenv('DB_port'))
}



app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/input", methods=['GET', 'POST'])
def information():
    if request.method == 'GET':
        return render_template("input.html")
    else:
        income = request.form['income']
        outcome = request.form['outcome']
        hbusage = request.form['usage']
        data = {
            'income': income,
            'outcome': outcome,
            'usage': hbusage
        }
        strSQL = 'INSERT INTO account'
        strSQL += '(income, outcome, hbusage) '
        strSQL += 'VALUES (%s, %s, %s)'

        my_insert_query(db_config, strSQL, data)

        return render_template("input.html", context=data)


@app.route("/review", methods=['GET','POST'])
def review():
    if request.method == "GET":
        #DB연결(x) -> all data row(using cursor) -> review.html에 rendering
        strSql = """
            SELECT * FROM account
        """
        rs = my_select_query(db_config, strSql)

        #rs -> [(,,,,), (,,,,), ... ]
        for row in rs:
            row[4].strftime("%Y-%m-%d %H:%M:%S") #created_at
            row[5].strftime("%Y-%m-%d %H:%M:%S") #updated_at

        return render_template("review.html", context=rs)
    else:
        from_date = request.form["from"] #09-25:18:00:00
        to_date = request.form["to"]
        print(from_date,to_date)

        year = datetime.now().year

        #문자열을 DATABASE의 format과 일치시키기 위해서, DATATIME Type으로 변경
        from_date = datetime.strptime(f"{year}-{from_date}", "%Y-%m-%d:%H:%M:%S")
        to_date = datetime.strptime(f"{year}-{to_date}", "%Y-%m-%d:%H:%M:%S")
        print(from_date, to_date)
        strSql = """
           SELECT * FROM account 
           WHERE created_at BETWEEN %s AND %s
        """
        data = (from_date, to_date)

        rs = my_select_query(db_config, strSql, data)
        print(rs)
        for row in rs:
            row[4].strftime("%Y-%m-%d %H:%M:%S") #created_at
            row[5].strftime("%Y-%m-%d %H:%M:%S") #updated_at

        return render_template("review.html", context=rs)

if __name__ == "__main__":
    app.run()