import mysql.connector

def connector_queries(conn, command):
    cnx = conn
    mycursor = cnx.cursor()
    mycursor.execute(command)
    return mycursor.fetchall()  


def search_by_institution(conn, keyword):
    return connector_queries(conn, f"SELECT * FROM courses WHERE institution LIKE '%{keyword}%' LIMIT 50;")

def search_by_course(conn, keyword):
    return connector_queries(conn, f"SELECT * FROM courses WHERE course LIKE '%{keyword}%' LIMIT 50;")

def get_most_common_course(conn):
    return connector_queries(conn, f"SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num DESC LIMIT 1"), connector_queries(conn, f"SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num ASC LIMIT 1")

def get_course_count_per_district(conn):
    return connector_queries(conn, f"SELECT district, COUNT(*) AS num_courses FROM courses GROUP BY district ORDER BY num_courses DESC")

def run_free_query(conn, sql):
    if sql.strip().upper().startswith("SELECT"):
        return connector_queries(conn, sql)
    else:
        return ("Error - Worng queiry")