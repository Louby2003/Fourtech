from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime

# ==================== USER SCHEMAS ====================

class UserCreate(BaseModel):
    """Schéma pour créer un utilisateur"""
    username: str = Field(..., min_length=3, max_length=50, description="Nom d'utilisateur unique")
    email: EmailStr = Field(..., description="Email valide")
    password: str = Field(..., min_length=4, max_length=100, description="Mot de passe")
    full_name: str = Field(..., min_length=2, max_length=100, description="Nom complet")
    
    @field_validator('username')
    def validate_username(cls, v):
        if not v.isalnum():
            raise ValueError('Le username doit contenir uniquement des lettres et chiffres')
        return v.lower()


class UserUpdate(BaseModel):
    """Schéma pour mettre à jour un utilisateur"""
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=4, max_length=100)
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)


class UserResponse(BaseModel):
    """Schéma pour la réponse utilisateur"""
    id: int
    username: str
    email: EmailStr
    full_name: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== STUDENT SCHEMAS ====================

class StudentCreate(BaseModel):
    """Schéma pour créer un étudiant"""
    nom: str = Field(..., min_length=2, max_length=50, description="Nom de l'étudiant")
    prenom: str = Field(..., min_length=2, max_length=50, description="Prénom de l'étudiant")
    email: EmailStr = Field(..., description="Email valide")
    matricule: str = Field(..., min_length=5, max_length=20, description="Numéro matricule unique")
    
    @field_validator('matricule')
    def validate_matricule(cls, v):
        if not v.isalnum():
            raise ValueError('Le matricule doit contenir uniquement des lettres et chiffres')
        return v.upper()


class StudentUpdate(BaseModel):
    """Schéma pour mettre à jour un étudiant"""
    nom: Optional[str] = Field(None, min_length=2, max_length=50)
    prenom: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    matricule: Optional[str] = Field(None, min_length=5, max_length=20)
    
    @field_validator('matricule')
    def validate_matricule(cls, v):
        if v is not None and not v.isalnum():
            raise ValueError('Le matricule doit contenir uniquement des lettres et chiffres')
        return v.upper() if v else v


class StudentResponse(BaseModel):
    """Schéma pour la réponse étudiant"""
    id: int
    nom: str
    prenom: str
    email: EmailStr
    matricule: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True