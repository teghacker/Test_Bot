from sqlite3 import *
import sqlite3

# def Creat_Users():
#     try:
#         connection = connect("teg.db")
#         cursor = connection.cursor()
#         cursor.execute('''CREATE TABLE Users(
#         id INTEGER PRIMARY KEY,
#         User_id INTEGER,
#         username TEXT);''')

#         connection.commit()
#     except (Exception, Error) as eror:
#         print("Error 404 : ", eror)
#     finally:
#         if connection:
#             cursor.close()
#             connection.close()


def ADD_Users(User_id, username):
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute("""INSERT INTO Users(User_id, username)  VALUES(?,?)""",(User_id, username))
        connection.commit()
    except (Exception, Error) as eror:
        print("Error 404 : ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def Read_Users():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute(f"select * from Users")
        a = cursor.fetchall()
        return a
    except (Exception, Error) as eror:
        print("Error 404 : ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()

'------------------------------------------------'

def Creat_Admins():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute('''CREATE TABLE Admins(
        id INTEGER PRIMARY KEY,
        Admin_id INTEGER);''')
        connection.commit()
    except (Exception, Error) as eror:
        print("Error 404 : ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()


def ADD_Admins(User_id):
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute("""INSERT INTO Admins(Admin_id)  VALUES(?)""", (User_id,))
        connection.commit()
    except (Exception, Error) as eror:
        print("Error 404 : ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()


def Read_Admins():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute(f"select * from Admins")
        a = cursor.fetchall()
        return a
    except (Exception, Error) as eror:
        print("Error 404 : ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()


def Delete_Admins(id):
    try:
        connection = sqlite3.connect("teg.db")
        cursor = connection.cursor()
        query = "DELETE FROM Admins WHERE Admin_id = ?"
        cursor.execute(query, (id,))
        connection.commit()
    except (Exception, sqlite3.Error) as error:
        print("Error 404 : ", error)
    finally:
        if connection:
            cursor.close()
            connection.close()


'----------------------------------------------------------------------------------------------------------------------------------------------------------'


def Creat():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute('''CREATE TABLE Users(
        id INTEGER PRIMARY KEY,
        U_id INTEGER,
        username TEXT,
        Foydalanuvchi TEXT NOT NULL,
        Sinf TEXT NOT NULL);''')

        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def Creat_Qod():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute('''CREATE TABLE Qod(
        id INTEGER PRIMARY KEY,
        Test_Qod INTEGER)''')
        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def Creat_test():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute('''CREATE TABLE Test(
        id INTEGER PRIMARY KEY,
        Test_Qod INTEGER NOT NULL,
        Test INTEGER NOT NULL,
        Javob Text NOT NULL)''')
        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def ADD_Qod(Test_Qod):
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute("""INSERT INTO Qod(Test_Qod)  VALUES(?)""",(Test_Qod,))
        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()


def ADD_Test(Test_Qod,Test,Javob):
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute("""INSERT INTO Test(Test_Qod, Test, Javob) VALUES(?,?,?)""", (Test_Qod,Test,Javob))
        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()





def ADD_User(U_id, username, Foydalanuvchi, Sinf):
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute("""INSERT INTO Users(U_id, username, Foydalanuvchi, Sinf)  VALUES(?,?,?,?)""",(U_id, username, Foydalanuvchi, Sinf))
        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def Update_User(a,b,c):
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute(f"""update Users set {a}='{b}' where U_id={c}""")
        connection.commit()
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def R_User():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute(f"select * from Users")
        a = cursor.fetchall()
        return a
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def R_Test():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute(f"select * from Test")
        a = cursor.fetchall()
        return a
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()



def R_Qod():
    try:
        connection = connect("teg.db")
        cursor = connection.cursor()
        cursor.execute(f"select * from Qod")
        a = cursor.fetchall()
        return a
    except (Exception, Error) as eror:
        print("Xato: ", eror)
    finally:
        if connection:
            cursor.close()
            connection.close()




def Delete_User_id(id):
    try:
        connection = sqlite3.connect("teg.db")
        cursor = connection.cursor()
        query = "DELETE FROM Users WHERE U_id = ?"
        cursor.execute(query, (id,))
        connection.commit()
    except (Exception, sqlite3.Error) as error:
        print("Xato: ", error)
    finally:
        if connection:
            cursor.close()
            connection.close()
        


def Delete_User_username(id):
    try:
        connection = sqlite3.connect("teg.db")
        cursor = connection.cursor()
        query = "DELETE FROM Users WHERE username = ?"
        cursor.execute(query, (id,))
        connection.commit()
    except (Exception, sqlite3.Error) as error:
        print("Xato: ", error)
    finally:
        if connection:
            cursor.close()
            connection.close()
















# Creat_Users()
# Creat_Admins()
# ADD_Admins(6529327665,)
# Creat()
# Creat_Qod()
# Creat_test()

