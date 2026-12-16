from fastapi import FastAPI 

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = FastAPI()

@app.get('/')
    
def index():
    
    return {'data':{'name':'Kin'}}

@app.get("/about")

def about():
    return{"name":"About page"}