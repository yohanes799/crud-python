import mysql.connector


def koneksi_database():
    connect = mysql.connector.connect(user='root', 
                              password='',
                              host='localhost',
                              database='student_management'
                              )

    return connect

databased = koneksi_database()

if databased.is_connected():
    print("Connected to MySQL database")

else:
    print("CKoneksi Database Gagal")


databased.close()
    