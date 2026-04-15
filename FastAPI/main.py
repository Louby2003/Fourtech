from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dependencies import init_db
from api.v1 import users, students

# Initialiser la base de données
init_db()

# Créer l'application FastAPI
app = FastAPI(
    title="API Gestion des Étudiants - Groupe FourTech",
    description="""
    API REST développée par le Groupe FourTech pour gérer les étudiants d'une école.
    
    ## Membres du groupe:
    - Antoine Loubentz
    - Joazard Love-Tania
    - Pierre Gasmane
    - Saint-Fleur Dieulinx
    
    ## Fonctionnalités:
    - Gestion complète des étudiants (CRUD)
    - Gestion des utilisateurs (CRUD)
    - Validation des données avec Pydantic
    - Base de données SQLite
    """,
    version="1.0.0",
    contact={
        "name": "Groupe FourTech",
        "email": "fourtech@example.com",
    },
)

# Ajouter CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclure les routers
app.include_router(users.router)
app.include_router(students.router)


@app.get("/", tags=["Root"])
def root():
    """Route racine"""
    return {
        "message": "Bienvenue sur l'API Gestion des Étudiants - Groupe FourTech",
        "documentation": "/docs",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Vérification de l'état de l'API"""
    return {"status": "healthy"}