from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from dependencies import get_db
from models import Student as StudentModel
from validation import StudentCreate, StudentUpdate, StudentResponse

router = APIRouter(prefix="/etudiants", tags=["Étudiants"])


@router.get("/", response_model=List[StudentResponse], status_code=status.HTTP_200_OK)
def get_all_students(db: Session = Depends(get_db)):
    """GET /etudiants - Lister tous les étudiants"""
    students = db.query(StudentModel).all()
    return students


@router.get("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
def get_student_by_id(id: int, db: Session = Depends(get_db)):
    """GET /etudiants/{id} - Obtenir un étudiant par son ID"""
    student = db.query(StudentModel).filter(StudentModel.id == id).first()
    
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Étudiant avec l'ID {id} non trouvé"
        )
    return student


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    """POST /etudiants - Créer un nouvel étudiant"""
    
    # Vérifier si email existe déjà
    existing_email = db.query(StudentModel).filter(StudentModel.email == student.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"L'email '{student.email}' existe déjà"
        )
    
    # Vérifier si matricule existe déjà
    existing_matricule = db.query(StudentModel).filter(StudentModel.matricule == student.matricule).first()
    if existing_matricule:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Le matricule '{student.matricule}' existe déjà"
        )
    
    nouvel_etudiant = StudentModel(
        nom=student.nom,
        prenom=student.prenom,
        email=student.email,
        matricule=student.matricule
    )
    
    db.add(nouvel_etudiant)
    db.commit()
    db.refresh(nouvel_etudiant)
    
    return nouvel_etudiant


@router.put("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
def update_student(id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    """PUT /etudiants/{id} - Modifier un étudiant existant"""
    
    student_existant = db.query(StudentModel).filter(StudentModel.id == id).first()
    
    if not student_existant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Étudiant avec l'ID {id} non trouvé"
        )
    
    # Vérifier unicité email
    if student.email:
        existing_email = db.query(StudentModel).filter(
            StudentModel.email == student.email,
            StudentModel.id != id
        ).first()
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"L'email '{student.email}' existe déjà"
            )
    
    # Vérifier unicité matricule
    if student.matricule:
        existing_matricule = db.query(StudentModel).filter(
            StudentModel.matricule == student.matricule,
            StudentModel.id != id
        ).first()
        if existing_matricule:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Le matricule '{student.matricule}' existe déjà"
            )
    
    update_data = student.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(student_existant, key, value)
    
    db.commit()
    db.refresh(student_existant)
    
    return student_existant


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(id: int, db: Session = Depends(get_db)):
    """DELETE /etudiants/{id} - Supprimer un étudiant"""
    
    student = db.query(StudentModel).filter(StudentModel.id == id).first()
    
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Étudiant avec l'ID {id} non trouvé"
        )
    
    db.delete(student)
    db.commit()
    
    return None