from Database import koneksi_database

def hapus_mahasiswa(nim):
    dbCall = koneksi_database()
    mydb = dbCall.cursor()

    sql = "DELETE FROM mahasiswa WHERE nim = %s"
    val = (nim,)

    mydb.execute(sql,val)
    dbCall.commit()

    print(mydb.rowcount, "record(s) deleted")


    mydb.close()
    dbCall.close()