from datetime import datetime, timedelta
from typing import List, Dict
from app.models.alert import Alert
from app.models.establishment import Establishment
from app.models.risk import Risk
from app.utils.constants import AlertStatus, Severity, RiskCategory
from bson import ObjectId
import logging

logger = logging.getLogger(__name__)


class RiskAnalysisService:
    @staticmethod
    async def analyze_establishment_risks(establishment_id: str) -> Dict[str, any]:
        establishment = await Establishment.get(ObjectId(establishment_id))
        if not establishment:
            return {}
        
        alerts = await Alert.find(
            Alert.establishment_id == ObjectId(establishment_id)
        ).to_list()
        
        active_alerts = [a for a in alerts if a.status == AlertStatus.ACTIVE]
        
        risk_breakdown = {}
        for alert in active_alerts:
            risk = await Risk.get(alert.risk_id)
            if risk:
                category = risk.category.value
                if category not in risk_breakdown:
                    risk_breakdown[category] = {
                        'count': 0,
                        'critical': 0,
                        'high': 0,
                        'medium': 0,
                        'low': 0
                    }
                risk_breakdown[category]['count'] += 1
                risk_breakdown[category][risk.severity.value] += 1
        
        expiring_licenses = []
        thirty_days_from_now = datetime.utcnow().date() + timedelta(days=30)
        for license in establishment.licenses:
            if license.expiry_date <= thirty_days_from_now:
                expiring_licenses.append(license)
        
        return {
            'establishment_id': establishment_id,
            'total_active_alerts': len(active_alerts),
            'risk_breakdown': risk_breakdown,
            'expiring_licenses_count': len(expiring_licenses),
            'expiring_licenses': expiring_licenses
        }
    
    @staticmethod
    async def check_license_expiry(establishment: Establishment) -> List[Dict]:
        expiring_soon = []
        thirty_days_from_now = datetime.utcnow().date() + timedelta(days=30)
        
        for license in establishment.licenses:
            if license.expiry_date <= thirty_days_from_now and license.status == "valid":
                days_until_expiry = (license.expiry_date - datetime.utcnow().date()).days
                expiring_soon.append({
                    'license_type': license.license_type,
                    'license_number': license.license_number,
                    'expiry_date': license.expiry_date,
                    'days_until_expiry': days_until_expiry
                })
        
        return expiring_soon
    
    @staticmethod
    async def get_risk_trends(establishment_id: str, days: int = 30) -> Dict:
        start_date = datetime.utcnow() - timedelta(days=days)
        
        alerts = await Alert.find(
            Alert.establishment_id == ObjectId(establishment_id),
            Alert.created_at >= start_date
        ).to_list()
        
        daily_counts = {}
        for alert in alerts:
            date_key = alert.created_at.date().isoformat()
            if date_key not in daily_counts:
                daily_counts[date_key] = 0
            daily_counts[date_key] += 1
        
        return {
            'period_days': days,
            'total_alerts': len(alerts),
            'daily_breakdown': daily_counts
        }
    
    @staticmethod
    async def calculate_risk_score(establishment_id: str) -> float:
        analysis = await RiskAnalysisService.analyze_establishment_risks(establishment_id)
        
        score = 0
        risk_breakdown = analysis.get('risk_breakdown', {})
        
        for category, data in risk_breakdown.items():
            score += data.get('critical', 0) * 10
            score += data.get('high', 0) * 5
            score += data.get('medium', 0) * 2
            score += data.get('low', 0) * 1
        
        score += analysis.get('expiring_licenses_count', 0) * 8
        
        return min(score, 100)
