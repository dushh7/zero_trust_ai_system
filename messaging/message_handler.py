# messaging/message_handler.py

from ai_model.classifier import MessageClassifier
from security.encryption import EncryptionManager
from database.db import get_connection
from messaging.audit_log import write_log


class MessageHandler:

    def __init__(self):
        self.ai = MessageClassifier()
        self.crypto = EncryptionManager()

    # =========================
    # SEND MESSAGE (CORE LOGIC)
    # =========================
    def send_message(self, sender, receiver, message):

        # =========================
        # INPUT VALIDATION (CRITICAL FIX)
        # =========================
        if not sender or not receiver or not message:
            return {
                "status": "failed",
                "error": "Sender, receiver, and message cannot be empty"
            }

        message = message.strip()

        if message == "":
            return {
                "status": "failed",
                "error": "Message cannot be empty"
            }

        try:
            # =========================
            # AI CLASSIFICATION
            # =========================
            result = self.ai.predict(message)
            label = result.get("label", "Normal")
            risk = result.get("risk_score", 0)

            # =========================
            # ENCRYPTION
            # =========================
            encrypted_msg = self.crypto.encrypt(message)

            # =========================
            # DATABASE INSERT (SAFE)
            # =========================
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO messages 
                (sender, receiver, message, encrypted_message, risk_level)
                VALUES (?, ?, ?, ?, ?)
            """, (sender, receiver, message, encrypted_msg, label))

            conn.commit()

        except Exception as e:
            conn.rollback()
            return {
                "status": "failed",
                "error": f"Database/Processing error: {str(e)}"
            }

        finally:
            conn.close()

        # =========================
        # AUDIT LOG (SAFE)
        # =========================
        try:
            write_log(
                "SEND_MESSAGE",
                f"{sender} -> {receiver} | Risk: {label} | Score: {risk}"
            )
        except:
            pass  # logging should NEVER break system

        return {
            "status": "success",
            "risk_level": label,
            "risk_score": risk
        }

    # =========================
    # GET MESSAGES (DECRYPTED)
    # =========================
    def get_messages(self, user):

        if not user:
            return []

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT sender, receiver, encrypted_message, risk_level, timestamp
                FROM messages
                WHERE receiver = ?
            """, (user,))

            rows = cursor.fetchall()

        except Exception:
            return []

        finally:
            conn.close()

        messages = []

        for row in rows:
            sender, receiver, enc_msg, risk, timestamp = row

            try:
                decrypted = self.crypto.decrypt(enc_msg)
            except:
                decrypted = "[Decryption Failed]"

            messages.append({
                "sender": sender,
                "receiver": receiver,
                "message": decrypted,
                "risk_level": risk,
                "timestamp": timestamp
            })

        return messages# messaging/message_handler.py

from ai_model.classifier import MessageClassifier
from security.encryption import EncryptionManager
from database.db import get_connection
from messaging.audit_log import write_log
from datetime import datetime
import pytz


class MessageHandler:

    def __init__(self):
        self.ai = MessageClassifier()
        self.crypto = EncryptionManager()

    # =========================
    # GET IST TIME (FIX FOR YOUR BUG)
    # =========================
    def get_ist_time(self):
        ist = pytz.timezone("Asia/Kolkata")
        return datetime.now(ist).strftime("%Y-%m-%d %H:%M:%S")

    # =========================
    # SEND MESSAGE (CORE LOGIC)
    # =========================
    def send_message(self, sender, receiver, message):

        # =========================
        # INPUT VALIDATION
        # =========================
        if not sender or not receiver or not message:
            return {
                "status": "failed",
                "error": "Sender, receiver, and message cannot be empty"
            }

        message = message.strip()

        if message == "":
            return {
                "status": "failed",
                "error": "Message cannot be empty"
            }

        conn = None

        try:
            # =========================
            # AI CLASSIFICATION
            # =========================
            result = self.ai.predict(message)
            label = result.get("label", "Normal")
            risk = result.get("risk_score", 0)

            # =========================
            # ENCRYPTION
            # =========================
            encrypted_msg = self.crypto.encrypt(message)

            # =========================
            # TIMESTAMP (FIXED IST)
            # =========================
            timestamp = self.get_ist_time()

            # =========================
            # DATABASE INSERT (SAFE)
            # =========================
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO messages 
                (sender, receiver, message, encrypted_message, risk_level, timestamp)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (sender, receiver, message, encrypted_msg, label, timestamp))

            conn.commit()

        except Exception as e:
            if conn:
                conn.rollback()
            return {
                "status": "failed",
                "error": f"Database/Processing error: {str(e)}"
            }

        finally:
            if conn:
                conn.close()

        # =========================
        # AUDIT LOG (NON-BLOCKING)
        # =========================
        try:
            write_log(
                "SEND_MESSAGE",
                f"{sender} -> {receiver} | Risk: {label} | Score: {risk} | Time: {timestamp}"
            )
        except:
            pass

        return {
            "status": "success",
            "risk_level": label,
            "risk_score": risk,
            "timestamp": timestamp
        }

    # =========================
    # GET MESSAGES (DECRYPTED)
    # =========================
    def get_messages(self, user):

        if not user:
            return []

        conn = None
        rows = []

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT sender, receiver, encrypted_message, risk_level, timestamp
                FROM messages
                WHERE receiver = ?
            """, (user,))

            rows = cursor.fetchall()

        except Exception:
            return []

        finally:
            if conn:
                conn.close()

        messages = []

        for row in rows:
            sender, receiver, enc_msg, risk, timestamp = row

            try:
                decrypted = self.crypto.decrypt(enc_msg)
            except:
                decrypted = "[Decryption Failed]"

            messages.append({
                "sender": sender,
                "receiver": receiver,
                "message": decrypted,
                "risk_level": risk,
                "timestamp": timestamp
            })

        return messages