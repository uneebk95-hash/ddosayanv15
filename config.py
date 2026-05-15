"""
Configuration module for Telegram DDOS Bot
Authorized security testing tool - BGMI server stress testing
"""
import os
from dotenv import load_dotenv
from typing import List, Dict, Any
import json
import logging

# Load environment variables
load_dotenv()

# Logging configuration
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class Config:
    """Central configuration management"""
    
    # Telegram Bot Configuration
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    ADMIN_IDS: List[int] = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()]
    OWNER_ID: int = int(os.getenv("OWNER_ID", "0"))
    
    # Attack Defaults
    DEFAULT_THREADS: int = 500
    DEFAULT_PACKET_SIZE: int = 1024  # bytes
    DEFAULT_DURATION: int = 60  # seconds
    MAX_THREADS: int = 5000
    MAX_DURATION: int = 300  # 5 minutes max
    MIN_DURATION: int = 10
    COOLDOWN_SECONDS: int = 30
    
    # BGMI Specific
    BGMI_DEFAULT_PORT: int = 17503
    BGMI_ALTERNATE_PORTS: List[int] = [17503, 20001, 20002, 21000, 22000]
    BGMI_PACKET_SIZE_MIN: int = 64
    BGMI_PACKET_SIZE_MAX: int = 4096
    
    # Proxy Configuration
    PROXY_FILE: str = "proxies.txt"
    MAX_PROXIES: int = 100
    
    # Database
    LOG_FILE: str = "attack_logs.json"
    USERS_FILE: str = "authorized_users.json"
    
    # Railway / Deployment
    IS_RAILWAY: bool = os.getenv("RAILWAY_SERVICE_ID") is not None
    PORT: int = int(os.getenv("PORT", "8080"))
    
    @classmethod
    def validate(cls) -> bool:
        """Validate critical configuration"""
        if not cls.BOT_TOKEN:
            logger.error("BOT_TOKEN not set!")
            return False
        if not cls.ADMIN_IDS:
            logger.error("No admin IDs configured!")
            return False
        return True


class UserManager:
    """Manage authorized users and permissions"""
    
    def __init__(self):
        self.users_file = Config.USERS_FILE
        self.users: Dict[str, Dict[str, Any]] = self._load_users()
    
    def _load_users(self) -> Dict[str, Dict[str, Any]]:
        """Load users from file"""
        try:
            if os.path.exists(self.users_file):
                with open(self.users_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading users: {e}")
        return {}
    
    def _save_users(self):
        """Save users to file"""
        try:
            with open(self.users_file, 'w') as f:
                json.dump(self.users, f, indent=4)
        except Exception as e:
            logger.error(f"Error saving users: {e}")
    
    def is_admin(self, user_id: int) -> bool:
        """Check if user is admin"""
        return user_id in Config.ADMIN_IDS or user_id == Config.OWNER_ID
    
    def is_authorized(self, user_id: int) -> bool:
        """Check if user is authorized to use the bot"""
        return self.is_admin(user_id) or str(user_id) in self.users
    
    def add_user(self, user_id: int, permissions: str = "user") -> bool:
        """Add a new authorized user"""
        try:
            uid = str(user_id)
            if uid not in self.users:
                self.users[uid] = {
                    "id": user_id,
                    "permissions": permissions,
                    "attacks": 0,
                    "added_date": __import__('datetime').datetime.now().isoformat(),
                    "active": True
                }
                self._save_users()
                return True
            return False
        except Exception as e:
            logger.error(f"Error adding user: {e}")
            return False
    
    def remove_user(self, user_id: int) -> bool:
        """Remove an authorized user"""
        try:
            uid = str(user_id)
            if uid in self.users:
                del self.users[uid]
                self._save_users()
                return True
            return False
        except Exception as e:
            logger.error(f"Error removing user: {e}")
            return False
    
    def get_user_info(self, user_id: int) -> Dict[str, Any]:
        """Get user information"""
        uid = str(user_id)
        if uid in self.users:
            return self.users[uid]
        return {}


class AttackLogger:
    """Log and track all attacks"""
    
    def __init__(self):
        self.log_file = Config.LOG_FILE
        self.logs: List[Dict[str, Any]] = self._load_logs()
    
    def _load_logs(self) -> List[Dict[str, Any]]:
        """Load attack logs"""
        try:
            if os.path.exists(self.log_file):
                with open(self.log_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading logs: {e}")
        return []
    
    def _save_logs(self):
        """Save attack logs"""
        try:
            with open(self.log_file, 'w') as f:
                json.dump(self.logs[-100:], f, indent=4)  # Keep last 100 logs
        except Exception as e:
            logger.error(f"Error saving logs: {e}")
    
    def add_log(self, user_id: int, username: str, method: str, 
                target_ip: str, target_port: int, duration: int, 
                status: str, packets_sent: int = 0):
        """Add an attack log entry"""
        try:
            log_entry = {
                "timestamp": __import__('datetime').datetime.now().isoformat(),
                "user_id": user_id,
                "username": username,
                "method": method,
                "target_ip": target_ip,
                "target_port": target_port,
                "duration": duration,
                "status": status,
                "packets_sent": packets_sent,
                "success": status == "completed"
            }
            self.logs.append(log_entry)
            self._save_logs()
        except Exception as e:
            logger.error(f"Error adding log: {e}")
    
    def get_user_logs(self, user_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """Get logs for a specific user"""
        user_logs = [log for log in self.logs if log["user_id"] == user_id]
        return user_logs[-limit:]
    
    def get_all_logs(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Get all logs"""
        return self.logs[-limit:]
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get attack statistics"""
        if not self.logs:
            return {
                "total_attacks": 0,
                "successful": 0,
                "failed": 0,
                "success_rate": 0,
                "methods_used": {},
                "total_packets": 0
            }
        
        total = len(self.logs)
        successful = sum(1 for log in self.logs if log.get("success"))
        failed = total - successful
        
        methods = {}
        for log in self.logs:
            method = log.get("method", "unknown")
            methods[method] = methods.get(method, 0) + 1
        
        return {
            "total_attacks": total,
            "successful": successful,
            "failed": failed,
            "success_rate": round((successful / total) * 100, 2) if total > 0 else 0,
            "methods_used": methods,
            "total_packets": sum(log.get("packets_sent", 0) for log in self.logs)
        }