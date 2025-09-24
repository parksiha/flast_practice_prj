import mysql.connector
import logging


#DB CONNECTION
def my_conn(df_config):
    try:
        conn = mysql.connector.connect(**df_config)
        cursor = conn.cursor()

        strSQL = 'SELECT DATABASE();'
        cursor.execute(strSQL)
        current_db = cursor.fetchone()
        logging.debug(f"현재접속된 DB: {current_db}")

        cursor.close()
        return conn
    except mysql.connector.Error as err:
        logging.error(f"DB 연결오류: {err}")

#로그레벨 설정(DEBUG, INFO, WARNING, ERROR, CRITICAL 여러단계가 존재함)
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s - %(message)s')


def my_select_query(db_config, strSql, data=()):
    try:
        conn = my_conn(db_config)
        cursor = conn.cursor()

        cursor.execute(strSql, data) #ready
        rs = cursor.fetchall() #return recordset
        return rs

    except Exception as err:
        logging.error(f"DB 관련 에러 : {err}")

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def my_insert_query(db_config, strSql, input_data):
    try:
        conn = my_conn(db_config)
        cursor = conn.cursor()
        if input_data["income"] == '':
            income = 0
        else:
            income = input_data["income"]
        if input_data["outcome"] == '':
            outcome = 0
        else:
            outcome = input_data["outcome"]
        if input_data["usage"] == '':
            usage = '내역없음'
        else:
            usage = input_data["usage"]

        # 데이터 바인딩
        values = (income, outcome, usage)
        cursor.execute(strSql, values)  # ready

        # 커밋
        conn.commit()

    except Exception as err:
        logging.error(f"DB 관련 에러 : {err}")

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()