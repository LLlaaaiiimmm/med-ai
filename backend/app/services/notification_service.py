import firebase_admin
from firebase_admin import credentials, messaging
from app.config import settings
from typing import List, Optional, Dict
import logging

logger = logging.getLogger(__name__)

if settings.FIREBASE_CREDENTIALS_PATH:
    try:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
        firebase_admin.initialize_app(cred)
    except Exception as e:
        logger.warning(f"Firebase initialization failed: {str(e)}")


class NotificationService:
    @staticmethod
    async def send_push_notification(
        device_token: str,
        title: str,
        body: str,
        data: Optional[Dict[str, str]] = None
    ) -> bool:
        try:
            message = messaging.Message(
                notification=messaging.Notification(
                    title=title,
                    body=body,
                ),
                data=data or {},
                token=device_token,
            )
            
            response = messaging.send(message)
            logger.info(f"Push notification sent successfully: {response}")
            return True
        
        except Exception as e:
            logger.error(f"Failed to send push notification: {str(e)}")
            return False
    
    @staticmethod
    async def send_push_notification_to_multiple(
        device_tokens: List[str],
        title: str,
        body: str,
        data: Optional[Dict[str, str]] = None
    ) -> Dict[str, int]:
        try:
            message = messaging.MulticastMessage(
                notification=messaging.Notification(
                    title=title,
                    body=body,
                ),
                data=data or {},
                tokens=device_tokens,
            )
            
            response = messaging.send_multicast(message)
            logger.info(f"Push notifications sent: {response.success_count} successful, {response.failure_count} failed")
            
            return {
                'success_count': response.success_count,
                'failure_count': response.failure_count
            }
        
        except Exception as e:
            logger.error(f"Failed to send push notifications: {str(e)}")
            return {'success_count': 0, 'failure_count': len(device_tokens)}
    
    @staticmethod
    async def send_alert_notification(
        device_token: str,
        alert_title: str,
        alert_description: str,
        alert_id: str
    ) -> bool:
        return await NotificationService.send_push_notification(
            device_token=device_token,
            title=f"New Alert: {alert_title}",
            body=alert_description,
            data={
                'type': 'alert',
                'alert_id': alert_id
            }
        )
    
    @staticmethod
    async def send_action_reminder(
        device_token: str,
        action_title: str,
        deadline: str,
        action_id: str
    ) -> bool:
        return await NotificationService.send_push_notification(
            device_token=device_token,
            title=f"Action Due: {action_title}",
            body=f"This action is due on {deadline}",
            data={
                'type': 'action',
                'action_id': action_id
            }
        )
