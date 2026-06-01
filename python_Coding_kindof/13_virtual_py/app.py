from fastapi import FastAPI, UploadFile, File
app = FastAPI()

@app.get('/')
def home():
    return {'data': 'welcome to home page'}

@app.get('/contact')
def contact():
    return {'data': 'welcome to contact page'}


@app.post('/upload')
def handleImage(files: UploadFile = File(...)):
    print(files)
    return {'filename': files.filename}


import uvicorn 
uvicorn.run(app)   




# from fastapi import FastAPI, UploadFile, File
# from typing import Annotated
# from pydantic import WithJsonSchema # Requires Pydantic V2
# import uvicorn

# app = FastAPI()

# # This tells Swagger UI to stop assuming "string" text boxes and use the "binary" file picker instead
# SwaggerFriendlyFile = Annotated[UploadFile, WithJsonSchema({"type": "string", "format": "binary"})]

# @app.get('/')
# def home():
#     return {'data': 'welcome to home page'}
# @app.get('/contact')
# def contact():
#     return {'data': 'welcome to contact page'}

# @app.post('/upload')
# # Swap out 'UploadFile' for our Swagger-friendly variable 
# def handleImage(files: list[SwaggerFriendlyFile] = File(...)):
#     filenames = [file.filename for file in files]
#     print(filenames)
#     return {'status': 'got the file', 'count': len(filenames)}

# if __name__ == "__main__":
#     uvicorn.run(app)
