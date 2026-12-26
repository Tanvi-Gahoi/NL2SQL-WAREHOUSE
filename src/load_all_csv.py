import duckdb 
from pathlib import Path

#database connection
con_obj = duckdb.connect("data/warehouse/warehouse.duckdb")

#path where all the csv files exists 
path_obj = Path ("data/raw/")
list_of_csv_files = list(path_obj.glob("*.csv"))
print ("Total number of files : " , list_of_csv_files)

#code to load all the csv's into DUCKDB database in the form of tables using loop
for files in list_of_csv_files :
    table_name = files.stem.replace("olist_","").replace("_dataset","")
    table_name = "raw_"+ table_name
    print ("Loading File -------" , files.name)

    #sql query for creating tables in the database 
    con_obj.execute(f"""
    CREATE OR REPLACE TABLE {table_name} AS
    SELECT *
    FROM read_csv_auto(?)
    """,[str(files)])#list is being passed to the execute() as a parameter and duckDB will bind the 1st parameter with 1st ?

    print ("Created table -------", table_name)

print ("All Tables ---------")
print(con_obj.execute("show tables").fetchall())

con_obj.close()



    