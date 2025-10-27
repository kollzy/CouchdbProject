import couchdb

server = couchdb.Server('http://admin:password@127.0.0.1:5984/')
db = server['movies']                 
doc = db['movie-tt0114709']           
print(doc)