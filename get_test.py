import pycouchdb


server = pycouchdb.Server("http://admin:password@127.0.0.1:5984/")
db = server.database("movies")

# GET 
doc = db.get("movie-tt0114709")
print(doc)
