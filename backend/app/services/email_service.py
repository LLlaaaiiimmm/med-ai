import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Template
from app.config import settings
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


class EmailService:
    @staticmethod
    async def send_email(
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str] = None
    ) -> bool:
        try:
            message = MIMEMultipart("alternative")
            message["From"] = f"{settings.SMTP_FROM_NAME} <{settings.SMTP_FROM_EMAIL}>"
            message["To"] = to_email
            message["Subject"] = subject
            
            if text_content:
                text_part = MIMEText(text_content, "plain")
                message.attach(text_part)
            
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            await aiosmtplib.send(
                message,
                hostname=settings.SMTP_HOST,
                port=settings.SMTP_PORT,
                username=settings.SMTP_USER,
                password=settings.SMTP_PASSWORD,
                start_tls=True
            )
            
            logger.info(f"Email sent successfully to {to_email}")
            return True
        
        except Exception as e:
            logger.error(f"Failed to send email to {to_email}: {str(e)}")
            return False
    
    @staticmethod
    async def send_welcome_email(user_email: str, user_name: str) -> bool:
        subject = "Welcome to Risk Monitor!"
        html_content = f"""
        <html>
            <body>
                <h1>Welcome to Risk Monitor, {user_name}!</h1>
                <p>Thank you for registering with our platform.</p>
                <p>You can now start managing risks for your establishments.</p>
                <br>
                <p>Best regards,<br>Risk Monitor Team</p>
            </body>
        </html>
        """
        
        return await EmailService.send_email(user_email, subject, html_content)
    
    @staticmethod
    async def send_password_reset_email(user_email: str, reset_token: str) -> bool:
        reset_link = f"{settings.FRONTEND_URL}/reset-password?token={reset_token}"
        subject = "Password Reset Request"
        html_content = f"""
        <html>
            <body>
                <h1>Password Reset Request</h1>
                <p>You requested to reset your password.</p>
                <p>Click the link below to reset your password:</p>
                <a href="{reset_link}">{reset_link}</a>
                <p>This link will expire in 1 hour.</p>
                <p>If you didn't request this, please ignore this email.</p>
                <br>
                <p>Best regards,<br>Risk Monitor Team</p>
            </body>
        </html>
        """
        
        return await EmailService.send_email(user_email, subject, html_content)
    
    @staticmethod
    async def send_alert_notification(user_email: str, alert_title: str, alert_description: str) -> bool:
        subject = f"New Alert: {alert_title}"
        html_content = f"""
        <html>
            <body>
                <h1>New Alert Created</h1>
                <h2>{alert_title}</h2>
                <p>{alert_description}</p>
                <p>Please check your Risk Monitor dashboard for more details.</p>
                <br>
                <p>Best regards,<br>Risk Monitor Team</p>
            </body>
        </html>
        """
        
        return await EmailService.send_email(user_email, subject, html_content)
    
    @staticmethod
    async def send_license_expiry_notification(
        user_email: str,
        establishment_name: str,
        license_type: str,
        expiry_date: str
    ) -> bool:
        subject = f"License Expiring Soon: {license_type}"
        html_content = f"""
        <html>
            <body>
                <h1>License Expiring Soon</h1>
                <p>The {license_type} for {establishment_name} will expire on {expiry_date}.</p>
                <p>Please take action to renew this license.</p>
                <br>
                <p>Best regards,<br>Risk Monitor Team</p>
            </body>
        </html>
        """
        
        return await EmailService.send_email(user_email, subject, html_content)
