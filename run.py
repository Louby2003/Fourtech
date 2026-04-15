import uvicorn
import sys
import os

# Ajoute le dossier FastAPI au chemin Python
fastapi_path = os.path.join(os.path.dirname(__file__), 'FastAPI')
sys.path.insert(0, fastapi_path)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
