import psycopg2


def main():
    conn = psycopg2.connect('postgres://avnadmin:AVNS_CnJn4Niy2hUPf-pawsa@pg-269a8fea-skill-skillnavigator-1.e.aivencloud.com:25706/defaultdb?sslmode=require')

    query_sql = 'SELECT VERSION()'

    cur = conn.cursor()
    cur.execute(query_sql)

    version = cur.fetchone()[0]
    print(version)


if __name__ == "__main__":
    main()