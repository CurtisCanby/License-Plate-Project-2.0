import sqlite3
from PIL import Image

def create_table():
    # Connect to the SQLite database (or create it if it doesn't exist)
    connection_obj = sqlite3.connect('plates.db')

    # Create a cursor object to interact with the database
    cursor_obj = connection_obj.cursor()

    # Drop the plates table if it already exists (for clean setup)
    # cursor_obj.execute("DROP TABLE IF EXISTS plates")
    #table_creation_query = """
    #    CREATE TABLE plates (
    #        ID            INTEGER  PRIMARY KEY AUTOINCREMENT,
    #        Image                              BLOB              NOT NULL,
    #        Plate_Number                       CHAR(25)          NOT NULL,
    #        Date_Uploaded DATETIME DEFAULT     CURRENT_TIMESTAMP,
    #        Confidence                         REAL
    #    );
    #"""
    # SQL query to create the table if it doesn't already exist.
    # Does not mess with existing data
    table_creation_query = """
         CREATE TABLE IF NOT EXISTS plates (
            ID            INTEGER  PRIMARY KEY AUTOINCREMENT,
            Image                              BLOB              NOT NULL,
            Plate_Number                       CHAR(25)          NOT NULL,
            Date_Uploaded DATETIME DEFAULT     CURRENT_TIMESTAMP,
            Confidence                         REAL
         );
     """

    # Execute the table creation query
    cursor_obj.execute(table_creation_query)

    # Confirm that the table has been created
    print("Table is Ready")

    # Close the connection to the database
    connection_obj.close()

def convertToBinaryData(filename):
    
    # Convert binary format to images 
    # or files data
    with open(filename, 'rb') as file:
        blobData = file.read()
    return blobData


def insertBLOB(photo, plate_number, confidence):
    try:
        
        # Using connect method for establishing
        # a connection
        sqliteConnection = sqlite3.connect('plates.db')
        cursor = sqliteConnection.cursor()
        print("Connected to SQLite")
        
        # insert query
        sqlite_insert_blob_query = """ INSERT INTO Plates
                                  (ID, Image, Plate_Number, Confidence) VALUES (null, ?, ?, ?)"""
        
        # Converting human readable file into 
        # binary data
        empPhoto = convertToBinaryData(photo)
        
        # Convert data into tuple format
        data_tuple = (empPhoto, plate_number, confidence)
        
        # using cursor object executing our query
        cursor.execute(sqlite_insert_blob_query, data_tuple)
        sqliteConnection.commit()
        print("Image and file inserted successfully as a BLOB into a table")
        cursor.close()

    except sqlite3.Error as error:
        print("Failed to insert blob data into sqlite table", error)
    
    finally:
        if sqliteConnection:
            sqliteConnection.close()
            print("the sqlite connection is closed")

#CAN DELETE as this is only if you want to stick the photos in a folder instead of directly inserting into gallery
# Function for Convert Binary 
# Data to Human Readable Format
def convert_data(data, file_name):
    
    # Convert binary format to 
    # images or files data
    with open(file_name, 'wb') as file:
        file.write(data)
    img = Image.open(file_name)
    print(img)


# Update this section to work with UI code
def getData():
    try:
        
        # Using connect method for establishing
        # a connection
        con = sqlite3.connect('plates.db')
        cursor = con.cursor()
        print("Connected Successfully")

        # Search from table query
        query = "SELECT * FROM plates"

        # using cursor object executing our query
        cursor.execute(query)
        
        # fectching all records from cursor object
        records = cursor.fetchall()
        
        # using for loop retrieving one by one 
        # rows or data
        # for row in records:
            
        #     id = row[0]
        #     print(id)

        #     number = row[2]
        #     print("Plate Number = ", number)

        #     date_uploaded = row[3]
        #     print("Date Uploaded = ", date_uploaded)
            
        #     # storing image (currently in binary format)
        #     image = row[1]
            
        #     # Will call function to place in folder. Does not place in gallery
        #     # calling above convert_data() for converting
        #     # binary data to human readable
        #     convert_data(image, "images/" + number + ".png")

        # If we don't have any records in our database,
        # then print this
        if len(records) == 0:
            print("Sorry! Please Insert some data before reading from the database.")

        return records

    # print exception if found any during program
    # is running
    except sqlite3.Error as error:
        print(format(error))

    # using finally, closing the connection 
    # (con) object
    finally:
        if con:
            con.close()
            print("SQLite connection is closed")