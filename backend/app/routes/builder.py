"""
Routes API pour le mode Builder
Endpoints pour créer et éditer des cas de positionnement
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
from typing import Optional
import os
import uuid
from datetime import datetime

from app.schemas.positioning_schema import (
    PositioningCase,
    CreateCaseRequest,
    SetupImage,
    RadioReference,
    Pedagogie,
    CaseMetadata,
)
from app.config import settings

router = APIRouter()

# Storage temporaire en mémoire (à remplacer par DB)
builder_cases = {}

def save_uploaded_file(file: UploadFile, directory: str) -> str:
    """Sauvegarde un fichier uploadé et retourne l'URL"""
    # Créer le dossier s'il n'existe pas
    os.makedirs(directory, exist_ok=True)
    
    # Générer un nom unique
    file_extension = file.filename.split(".")[-1]
    unique_filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = os.path.join(directory, unique_filename)
    
    # Sauvegarder le fichier
    with open(file_path, "wb") as f:
        f.write(file.file.read())
    
    # Retourner l'URL relative
    return f"/{file_path}"

@router.post("/create-case")
async def create_case(request: CreateCaseRequest):
    """
    Crée un nouveau cas vide
    """
    case_id = str(uuid.uuid4())
    
    metadata = CaseMetadata(
        id=case_id,
        name=request.name,
        anatomie=request.anatomie,
        difficulte=request.difficulte,
        incidence=request.incidence,
        sourceImage=request.sourceImage or "",
        createurNom=request.createurNom,
        createurEmail=request.createurEmail,
    )
    
    # Créer un cas minimal (sera complété par les uploads)
    case = {
        "metadata": metadata.dict(),
        "setupImage": None,
        "radioReference": None,
        "pedagogie": {
            "tolerance": "normal",
            "afficherAides": True,
            "consignes": "",
            "indices": [],
        },
        "imagesErreurs": [],
    }
    
    builder_cases[case_id] = case
    
    return {"case_id": case_id, "metadata": metadata}

@router.post("/cases/{case_id}/upload-setup-image")
async def upload_setup_image(
    case_id: str,
    file: UploadFile = File(...)
):
    """
    Upload l'image de positionnement (setup)
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    # Valider l'extension
    file_extension = file.filename.split(".")[-1].lower()
    if file_extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Extension non autorisée. Autorisées: {settings.ALLOWED_EXTENSIONS}"
        )
    
    # Sauvegarder le fichier
    file_url = save_uploaded_file(file, settings.POSITIONING_IMAGES_DIR)
    
    # Mettre à jour le cas
    builder_cases[case_id]["setupImage"] = {
        "url": file_url,
        "croixReference": None,
        "croixZoneValide": None,
        "diaphragmeReference": None,
        "diaphragmeZoneValide": None,
        "annotations": [],
    }
    
    return {"message": "Image de setup uploadée", "url": file_url}

@router.post("/cases/{case_id}/upload-reference-image")
async def upload_reference_image(
    case_id: str,
    file: UploadFile = File(...)
):
    """
    Upload l'image radio de référence
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    # Valider l'extension
    file_extension = file.filename.split(".")[-1].lower()
    if file_extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Extension non autorisée. Autorisées: {settings.ALLOWED_EXTENSIONS}"
        )
    
    # Sauvegarder le fichier
    file_url = save_uploaded_file(file, settings.REFERENCE_IMAGES_DIR)
    
    # Mettre à jour le cas
    builder_cases[case_id]["radioReference"] = {
        "url": file_url,
        "zonesAnatomiques": [],
        "criteresQualite": [],
        "annotationsGenerales": [],
        "masquable": True,
    }
    
    return {"message": "Image de référence uploadée", "url": file_url}

@router.put("/cases/{case_id}/setup-positioning")
async def update_setup_positioning(
    case_id: str,
    data: dict
):
    """
    Met à jour les données de positionnement (croix, diaphragme, zones)
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    case = builder_cases[case_id]
    
    if not case["setupImage"]:
        raise HTTPException(
            status_code=400,
            detail="Image de setup non uploadée"
        )
    
    # Mettre à jour les données de positionnement
    if "croixReference" in data:
        case["setupImage"]["croixReference"] = data["croixReference"]
    if "croixZoneValide" in data:
        case["setupImage"]["croixZoneValide"] = data["croixZoneValide"]
    if "diaphragmeReference" in data:
        case["setupImage"]["diaphragmeReference"] = data["diaphragmeReference"]
    if "diaphragmeZoneValide" in data:
        case["setupImage"]["diaphragmeZoneValide"] = data["diaphragmeZoneValide"]
    if "annotations" in data:
        case["setupImage"]["annotations"] = data["annotations"]
    
    return {"message": "Positionnement mis à jour", "setupImage": case["setupImage"]}

@router.put("/cases/{case_id}/reference-annotations")
async def update_reference_annotations(
    case_id: str,
    data: dict
):
    """
    Met à jour les annotations de l'image de référence
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    case = builder_cases[case_id]
    
    if not case["radioReference"]:
        raise HTTPException(
            status_code=400,
            detail="Image de référence non uploadée"
        )
    
    # Mettre à jour les annotations
    if "zonesAnatomiques" in data:
        case["radioReference"]["zonesAnatomiques"] = data["zonesAnatomiques"]
    if "criteresQualite" in data:
        case["radioReference"]["criteresQualite"] = data["criteresQualite"]
    if "annotationsGenerales" in data:
        case["radioReference"]["annotationsGenerales"] = data["annotationsGenerales"]
    
    return {"message": "Annotations mises à jour"}

@router.put("/cases/{case_id}/pedagogie")
async def update_pedagogie(
    case_id: str,
    pedagogie: Pedagogie
):
    """
    Met à jour les paramètres pédagogiques
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    builder_cases[case_id]["pedagogie"] = pedagogie.dict()
    
    return {"message": "Paramètres pédagogiques mis à jour"}

@router.get("/cases/{case_id}")
async def get_builder_case(case_id: str):
    """
    Récupère un cas complet pour le builder
    (avec toutes les zones de validation)
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    return builder_cases[case_id]

@router.get("/cases")
async def list_builder_cases():
    """
    Liste tous les cas en cours de création
    """
    return [
        {
            "id": case_id,
            "metadata": case["metadata"],
            "hasSetupImage": case["setupImage"] is not None,
            "hasReferenceImage": case["radioReference"] is not None,
        }
        for case_id, case in builder_cases.items()
    ]

@router.delete("/cases/{case_id}")
async def delete_case(case_id: str):
    """
    Supprime un cas
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    # TODO: Supprimer aussi les fichiers images
    del builder_cases[case_id]
    
    return {"message": "Cas supprimé"}

@router.post("/cases/{case_id}/finalize")
async def finalize_case(case_id: str):
    """
    Finalise un cas et le rend disponible pour les étudiants
    """
    if case_id not in builder_cases:
        raise HTTPException(status_code=404, detail="Cas non trouvé")
    
    case = builder_cases[case_id]
    
    # Vérifier que tout est rempli
    if not case["setupImage"]:
        raise HTTPException(
            status_code=400,
            detail="Image de setup manquante"
        )
    if not case["radioReference"]:
        raise HTTPException(
            status_code=400,
            detail="Image de référence manquante"
        )
    if not case["setupImage"]["croixReference"]:
        raise HTTPException(
            status_code=400,
            detail="Position de référence de la croix manquante"
        )
    if not case["setupImage"]["diaphragmeReference"]:
        raise HTTPException(
            status_code=400,
            detail="Position de référence du diaphragme manquante"
        )
    
    # TODO: Sauvegarder dans la base de données étudiants
    # Pour l'instant, on le copie juste dans student.cases_db
    from app.routes import student
    student.cases_db[case_id] = case
    
    return {"message": "Cas finalisé et publié", "case_id": case_id}