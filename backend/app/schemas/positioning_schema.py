"""
Schémas Pydantic pour les cas de positionnement
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Literal, Union
from datetime import datetime

# ========== ZONES & SHAPES ==========
class PointPosition(BaseModel):
    """Position d'un point (x, y)"""
    x: float
    y: float

class CircleZone(BaseModel):
    """Zone circulaire"""
    type: Literal["circle"] = "circle"
    x: float
    y: float
    radius: float

class RectangleZone(BaseModel):
    """Zone rectangulaire"""
    type: Literal["rectangle"] = "rectangle"
    x: float
    y: float
    width: float
    height: float

Zone = Union[CircleZone, RectangleZone]

class DiaphragmePosition(BaseModel):
    """Position du diaphragme (collimation)"""
    top: float
    bottom: float
    left: float
    right: float

class DiaphragmeValidationZone(BaseModel):
    """Zones de validation pour le diaphragme"""
    topRange: tuple[float, float]
    bottomRange: tuple[float, float]
    leftRange: tuple[float, float]
    rightRange: tuple[float, float]

# ========== VALIDATION ==========
class StudentAttempt(BaseModel):
    """Tentative d'un étudiant"""
    croixPosition: PointPosition
    diaphragmePosition: DiaphragmePosition
    timestamp: datetime = Field(default_factory=datetime.now)

class ValidationResult(BaseModel):
    """Résultat de validation"""
    croixValide: bool
    croixDistance: float
    diaphragmeValide: bool
    diaphragmeDetails: dict
    score: int
    feedback: str
    tentative: int

# ========== REQUESTS ==========
class ValidatePositioningRequest(BaseModel):
    """Requête de validation de positionnement"""
    caseId: str
    croixPosition: PointPosition
    diaphragmePosition: DiaphragmePosition

# ========== BUILDER SCHEMAS ==========

class Annotation(BaseModel):
    """Annotation sur une image"""
    id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    type: Literal["arrow", "circle", "rectangle", "text"]
    position: PointPosition
    text: Optional[str] = None
    color: str = "#ff0000"

class SetupImage(BaseModel):
    """Image de positionnement (setup)"""
    url: str
    croixReference: Optional[PointPosition] = None
    croixZoneValide: Optional[CircleZone] = None
    diaphragmeReference: Optional[DiaphragmePosition] = None
    diaphragmeZoneValide: Optional[DiaphragmeValidationZone] = None
    annotations: List[Annotation] = []

class ZoneAnatomique(BaseModel):
    """Zone anatomique sur l'image de référence"""
    nom: str
    position: Zone
    description: str = ""

class CritereQualite(BaseModel):
    """Critère de qualité radiologique"""
    nom: str
    description: str
    points: List[PointPosition] = []

class RadioReference(BaseModel):
    """Image radio de référence"""
    url: str
    zonesAnatomiques: List[ZoneAnatomique] = []
    criteresQualite: List[CritereQualite] = []
    annotationsGenerales: List[Annotation] = []
    masquable: bool = True

class Indice(BaseModel):
    """Indice pédagogique"""
    ordre: int
    texte: str
    type: Literal["conseil", "anatomie", "technique"] = "conseil"

class Pedagogie(BaseModel):
    """Paramètres pédagogiques"""
    tolerance: Literal["strict", "normal", "souple"] = "normal"
    afficherAides: bool = True
    consignes: str = ""
    indices: List[Indice] = []

class ImageErreur(BaseModel):
    """Image d'erreur commune à montrer"""
    url: str
    description: str
    typeErreur: Literal["centrage", "collimation", "rotation", "distance"]

class CaseMetadata(BaseModel):
    """Métadonnées d'un cas"""
    id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    name: str
    anatomie: str
    incidence: str
    difficulte: Literal["facile", "moyen", "difficile"] = "moyen"
    sourceImage: str = ""
    createurNom: str
    createurEmail: str
    dateCreation: datetime = Field(default_factory=datetime.now)
    dateModification: datetime = Field(default_factory=datetime.now)
    publie: bool = False

class PositioningCase(BaseModel):
    """Cas de positionnement complet"""
    metadata: CaseMetadata
    setupImage: Optional[SetupImage] = None
    radioReference: Optional[RadioReference] = None
    pedagogie: Pedagogie = Field(default_factory=Pedagogie)
    imagesErreurs: List[ImageErreur] = []

class CreateCaseRequest(BaseModel):
    """Requête de création d'un cas"""
    name: str
    anatomie: str
    incidence: str
    difficulte: Literal["facile", "moyen", "difficile"] = "moyen"
    sourceImage: Optional[str] = None
    createurNom: str
    createurEmail: str
