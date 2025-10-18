"""
Service de validation des positionnements
"""
import math
from app.schemas.positioning_schema import (
    PointPosition,
    CircleZone,
    RectangleZone,
    ValidationResult,
    StudentAttempt
)

class ValidationService:
    """Service de validation des positionnements"""
    
    @staticmethod
    def distance_between_points(p1: PointPosition, p2: PointPosition) -> float:
        """Calcule la distance euclidienne entre deux points"""
        return math.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)
    
    @staticmethod
    def is_point_in_circle(point: PointPosition, zone: CircleZone) -> bool:
        """Vérifie si un point est dans un cercle"""
        distance = ValidationService.distance_between_points(
            point,
            PointPosition(x=zone.x, y=zone.y)
        )
        return distance <= zone.radius
    
    @staticmethod
    def is_point_in_rectangle(point: PointPosition, zone: RectangleZone) -> bool:
        """Vérifie si un point est dans un rectangle"""
        return (
            zone.x <= point.x <= zone.x + zone.width and
            zone.y <= point.y <= zone.y + zone.height
        )
    
    @staticmethod
    def validate_diaphragme(student_diaphragme, validation_zones):
        """Valide le positionnement du diaphragme"""
        details = {
            "top": {
                "value": student_diaphragme.top,
                "range": list(validation_zones.topRange),
                "valid": validation_zones.topRange[0] <= student_diaphragme.top <= validation_zones.topRange[1]
            },
            "bottom": {
                "value": student_diaphragme.bottom,
                "range": list(validation_zones.bottomRange),
                "valid": validation_zones.bottomRange[0] <= student_diaphragme.bottom <= validation_zones.bottomRange[1]
            },
            "left": {
                "value": student_diaphragme.left,
                "range": list(validation_zones.leftRange),
                "valid": validation_zones.leftRange[0] <= student_diaphragme.left <= validation_zones.leftRange[1]
            },
            "right": {
                "value": student_diaphragme.right,
                "range": list(validation_zones.rightRange),
                "valid": validation_zones.rightRange[0] <= student_diaphragme.right <= validation_zones.rightRange[1]
            }
        }
        
        all_valid = all(side["valid"] for side in details.values())
        return all_valid, details
    
    @staticmethod
    def calculate_score(croix_valid: bool, croix_distance: float,
                       diaphragme_valid: bool, diaphragme_details: dict) -> int:
        """Calcule le score sur 100"""
        score = 0
        
        # Score croix (50 points max)
        if croix_valid:
            score += 50 - min(croix_distance, 25)
        else:
            score += max(0, 25 - croix_distance / 2)
        
        # Score diaphragme (50 points max, 12.5 par côté)
        for side, data in diaphragme_details.items():
            if data["valid"]:
                score += 12.5
        
        return int(round(score))
    
    @staticmethod
    def generate_feedback(croix_valid: bool, croix_distance: float,
                         diaphragme_valid: bool, diaphragme_details: dict,
                         score: int) -> str:
        """Génère un feedback textuel"""
        feedback_parts = []
        
        # Feedback global
        if score >= 90:
            feedback_parts.append("🎉 Excellent positionnement !")
        elif score >= 75:
            feedback_parts.append("✅ Bon positionnement, quelques ajustements possibles.")
        elif score >= 50:
            feedback_parts.append("⚠️ Positionnement acceptable mais perfectible.")
        else:
            feedback_parts.append("❌ Positionnement insuffisant, réessayez.")
        
        # Feedback sur la croix
        if not croix_valid:
            feedback_parts.append(f"\n📍 Croix : {croix_distance:.1f}px de la position idéale")
        else:
            feedback_parts.append(f"\n✓ Croix bien positionnée ({croix_distance:.1f}px)")
        
        # Feedback sur le diaphragme
        invalid_sides = [side for side, data in diaphragme_details.items() if not data["valid"]]
        if invalid_sides:
            sides_fr = {"top": "haut", "bottom": "bas", "left": "gauche", "right": "droit"}
            sides_text = ", ".join(sides_fr[s] for s in invalid_sides)
            feedback_parts.append(f"\n📐 Diaphragme : ajuster le côté {sides_text}")
        else:
            feedback_parts.append("\n✓ Diaphragme bien collimé")
        
        return "".join(feedback_parts)