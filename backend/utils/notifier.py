"""Notification service for alerts"""

import logging
from typing import List, Dict, Any, Optional
from backend.config import get_config

logger = logging.getLogger(__name__)
config = get_config()


class Notifier:
    """Handle notifications via multiple channels"""
    
    @staticmethod
    def send_email(
        recipient: str,
        subject: str,
        body: str,
        html_body: Optional[str] = None
    ) -> bool:
        """
        Send email notification
        
        Args:
            recipient: Email address
            subject: Email subject
            body: Email body (plain text)
            html_body: Email body (HTML)
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not config.MAIL_USERNAME or not config.MAIL_PASSWORD:
                logger.warning("Email configuration not set")
                return False
            
            # In production, use proper email service (SendGrid, AWS SES, etc.)
            logger.info(f"Would send email to {recipient}: {subject}")
            
            # Placeholder for actual email sending
            # import smtplib
            # from email.mime.text import MIMEText
            # from email.mime.multipart import MIMEMultipart
            
            return True
        
        except Exception as e:
            logger.error(f"Error sending email: {str(e)}")
            return False
    
    @staticmethod
    def send_sms(phone_number: str, message: str) -> bool:
        """
        Send SMS notification
        
        Args:
            phone_number: Phone number
            message: SMS message
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not config.TWILIO_ACCOUNT_SID or not config.TWILIO_AUTH_TOKEN:
                logger.warning("Twilio configuration not set")
                return False
            
            # In production, use Twilio API
            # from twilio.rest import Client
            # client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)
            # message = client.messages.create(
            #     body=message,
            #     from_=config.TWILIO_PHONE_NUMBER,
            #     to=phone_number
            # )
            
            logger.info(f"Would send SMS to {phone_number}: {message}")
            return True
        
        except Exception as e:
            logger.error(f"Error sending SMS: {str(e)}")
            return False
    
    @staticmethod
    def send_webhook(webhook_url: str, payload: Dict[str, Any]) -> bool:
        """
        Send webhook notification
        
        Args:
            webhook_url: Webhook URL
            payload: Webhook payload
        
        Returns:
            True if successful, False otherwise
        """
        try:
            import requests
            
            response = requests.post(
                webhook_url,
                json=payload,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                logger.info(f"Webhook sent successfully to {webhook_url}")
                return True
            else:
                logger.error(f"Webhook failed with status {response.status_code}")
                return False
        
        except Exception as e:
            logger.error(f"Error sending webhook: {str(e)}")
            return False
    
    @staticmethod
    def send_discord_notification(
        webhook_url: str,
        title: str,
        description: str,
        fields: Optional[List[Dict[str, str]]] = None,
        color: int = 0x00ff00
    ) -> bool:
        """
        Send Discord embed notification
        
        Args:
            webhook_url: Discord webhook URL
            title: Embed title
            description: Embed description
            fields: List of embed fields
            color: Embed color (hex)
        
        Returns:
            True if successful, False otherwise
        """
        try:
            import requests
            
            embed = {
                "title": title,
                "description": description,
                "color": color,
                "fields": fields or []
            }
            
            payload = {
                "embeds": [embed]
            }
            
            response = requests.post(webhook_url, json=payload, timeout=10)
            
            if response.status_code in [200, 204]:
                logger.info("Discord notification sent successfully")
                return True
            else:
                logger.error(f"Discord notification failed with status {response.status_code}")
                return False
        
        except Exception as e:
            logger.error(f"Error sending Discord notification: {str(e)}")
            return False
    
    @staticmethod
    def send_mint_alert(
        user: Dict[str, Any],
        mint: Dict[str, Any],
        alert_type: str = 'email'
    ) -> bool:
        """
        Send mint alert to user
        
        Args:
            user: User data
            mint: Mint data
            alert_type: Alert type (email, sms, webhook, in_app)
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if alert_type == 'email':
                subject = f"🚀 NFT Mint Alert: {mint.get('project_name')}"
                body = Notifier._format_mint_email(mint)
                return Notifier.send_email(user.get('email'), subject, body)
            
            elif alert_type == 'sms':
                message = f"🚀 {mint.get('project_name')} is live! Mint now: {mint.get('website')}"
                return Notifier.send_sms(user.get('phone_number'), message)
            
            elif alert_type == 'webhook':
                payload = {
                    'type': 'mint_alert',
                    'mint': mint,
                    'timestamp': __import__('datetime').datetime.utcnow().isoformat()
                }
                return Notifier.send_webhook(user.get('webhook_url'), payload)
            
            elif alert_type == 'in_app':
                # Store in-app notification in database
                logger.info(f"In-app notification for {user.get('username')}: {mint.get('project_name')}")
                return True
            
            return False
        
        except Exception as e:
            logger.error(f"Error sending mint alert: {str(e)}")
            return False
    
    @staticmethod
    def _format_mint_email(mint: Dict[str, Any]) -> str:
        """Format mint data as email body"""
        return f"""
NFT Mint Alert: {mint.get('project_name')}

Blockchain: {mint.get('blockchain')}
Mint Date: {mint.get('mint_date')}
Mint Price: {mint.get('mint_price')} {mint.get('mint_price_currency', 'USD')}
Supply: {mint.get('supply_limit')}
Whitelist Required: {'Yes' if mint.get('whitelist_required') else 'No'}

Website: {mint.get('website')}
Twitter: {mint.get('twitter')}
Discord: {mint.get('discord')}

Hype Score: {mint.get('hype_score')}/100
Risk Score: {mint.get('risk_score')}/100

Description:
{mint.get('description')}

---
This is an automated alert from NFT Minting Intelligence Platform.
Always DYOR (Do Your Own Research) before participating in any mint.
        """
