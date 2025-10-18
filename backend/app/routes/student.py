"""
Routes API pour le mode étudiant
"""
from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.positioning_schema import (
    ValidatePositioningRequest,
    ValidationResult,
    StudentAttempt,
    PointPosition,
    CircleZone,
    DiaphragmeValidationZone
)
from app.services.validation_service import ValidationService

router = APIRouter()

# Base de données en mémoire pour la démo
# Dans une vraie app, utiliser une vraie base de données
cases_db = {}

@router.get("/cases")
async def get_available_cases():
    """Liste tous les cas disponibles"""
    return [
        {
            "id": case_id,
            "name": f"Cas {case_id}",
        }
        for case_id in cases_db.keys()
    ]

@router.post("/validate")
async def validate_positioning(request: ValidatePositioningRequest):
    """
    Valide une tentative de positionnement
    """
    # Pour la démo, on crée un cas test si aucun n'existe
    if request.caseId not in cases_db:
        # Créer un cas de démo
        cases_db[request.caseId] = {
            "croixReference": PointPosition(x=400, y=300),
            "croixZoneValide": CircleZone(type="circle", x=400, y=300, radius=30),
            "diaphragmeZoneValide": DiaphragmeValidationZone(
                topRange=(140, 160),
                bottomRange=(440, 460),
                leftRange=(240, 260),
                rightRange=(540, 560)
            )
        }
    
    case = cases_db[request.caseId]
    
    # Valider la croix
    croix_distance = ValidationService.distance_between_points(
        request.croixPosition,
        case["croixReference"]
    )
    croix_valid = ValidationService.is_point_in_circle(
        request.croixPosition,
        case["croixZoneValide"]
    )
    
    # Valider le diaphragme
    diaphragme_valid, diaphragme_details = ValidationService.validate_diaphragme(
        request.diaphragmePosition,
        case["diaphragmeZoneValide"]
    )
    
    # Calculer le score
    score = ValidationService.calculate_score(
        croix_valid,
        croix_distance,
        diaphragme_valid,
        diaphragme_details
    )
    
    # Générer le feedback
    feedback = ValidationService.generate_feedback(
        croix_valid,
        croix_distance,
        diaphragme_valid,
        diaphragme_details,
        score
    )
    
    return ValidationResult(
        croixValide=croix_valid,
        croixDistance=croix_distance,
        diaphragmeValide=diaphragme_valid,
        diaphragmeDetails=diaphragme_details,
        score=score,
        feedback=feedback,
        tentative=1
    )