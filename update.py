
from Database import koneksi_database

def update_mahasiswa(nim_lama, nim_baru, nama, jurusan, umur):
    dbCall = koneksi_database()
    mydb = dbCall.cursor()

    sql = "UPDATE mahasiswa SET nim = %s, nama = %s, jurusan = %s, umur = %s WHERE nim = %s"
    val = (nim_baru, nama, jurusan, umur, nim_lama)

    mydb.execute(sql, val)
    dbCall.commit()

    print(mydb.rowcount, "record(s) affected")



    mydb.close()
    dbCall.close()