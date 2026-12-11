
from Database import koneksi_database

def tambah_mahasiswa(nim, nama, jurusan, umur):
    dbCall = koneksi_database()

    mydb = dbCall.cursor()

    #### insert tabel

    sql = "INSERT INTO mahasiswa ( nim, nama, jurusan, umur ) VALUES ( %s ,%s, %s, %s)"
    val = (nim, nama, jurusan, umur )

    mydb.execute(sql, val)
    dbCall.commit()

    print(mydb.rowcount, "record inserted.")

    mydb.close()
    dbCall.close()