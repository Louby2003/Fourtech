from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from dependencies import get_db
from models import User as UserModel
from validation import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Utilisateurs"])


@router.get("/", response_model=List[UserResponse], status_code=status.HTTP_200_OK)
def get_all_users(db: Session = Depends(get_db)):
    """GET /users - Lister tous les utilisateurs"""
    users = db.query(UserModel).all()
    return users


@router.get("/{id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
def get_user_by_id(id: int, db: Session = Depends(get_db)):
    """GET /users/{id} - Obtenir un utilisateur par son ID"""
    user = db.query(UserModel).filter(UserModel.id == id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Utilisateur avec l'ID {id} non trouvé"
        )
    return user


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """POST /users - Créer un nouvel utilisateur"""
    
    # Vérifier si username existe déjà
    existing_username = db.query(UserModel).filter(UserModel.username == user.username).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Le username '{user.username}' existe déjà"
        )
    
    # Vérifier si email existe déjà
    existing_email = db.query(UserModel).filter(UserModel.email == user.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"L'email '{user.email}' existe déjà"
        )
    
    nouvel_user = UserModel(
        username=user.username,
        email=user.email,
        password=user.password,
        full_name=user.full_name
    )
    
    db.add(nouvel_user)
    db.commit()
    db.refresh(nouvel_user)
    
    return nouvel_user


@router.put("/{id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
def update_user(id: int, user: UserUpdate, db: Session = Depends(get_db)):
    """PUT /users/{id} - Modifier un utilisateur existant"""
    
    user_existant = db.query(UserModel).filter(UserModel.id == id).first()
    
    if not user_existant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Utilisateur avec l'ID {id} non trouvé"
        )
    
    # Vérifier unicité username
    if user.username:
        existing_username = db.query(UserModel).filter(
            UserModel.username == user.username,
            UserModel.id != id
        ).first()
        if existing_username:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Le username '{user.username}' existe déjà"
            )
    
    # Vérifier unicité email
    if user.email:
        existing_email = db.query(UserModel).filter(
            UserModel.email == user.email,
            UserModel.id != id
        ).first()
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"L'email '{user.email}' existe déjà"
            )
    
    update_data = user.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user_existant, key, value)
    
    db.commit()
    db.refresh(user_existant)
    
    return user_existant


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int, db: Session = Depends(get_db)):
    """DELETE /users/{id} - Supprimer un utilisateur"""
    
    user = db.query(UserModel).filter(UserModel.id == id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Utilisateur avec l'ID {id} non trouvé"
        )
    
    db.delete(user)
    db.commit()
    
    return None