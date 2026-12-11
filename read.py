from Database import koneksi_database

def lihat_mahasiswa(): 
    dbCall = koneksi_database()

    mydb = dbCall.cursor()

    mydb.execute("SELECT * FROM mahasiswa")
    myresult = mydb.fetchall()

    for x in myresult:
        print(x)

    mydb.close()
    dbCall.close()