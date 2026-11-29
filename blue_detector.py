import time
import os

# مسار سجل المصادقة في Kali Linux
LOG_FILE = "/var/log/auth.log" 
THRESHOLD = 2 # عدد المحاولات الفاشلة لاعتبارها هجوماً

def monitor_logs():
    print("🛡️ [BLUE TEAM] Monitoring SSH logs for brute force attacks...")
    print("Press Ctrl+C to stop.\n")
    
    if not os.path.exists(LOG_FILE):
        print(f"⚠️ Log file {LOG_FILE} not found. Make sure rsyslog is installed.")
        return

    failed_attempts = 0

    with open(LOG_FILE, "r") as file:
        # الانتقال إلى نهاية الملف لقراءة الأحداث الجديدة فقط
        file.seek(0, 2) 
        
        while True:
            line = file.readline()
            if not line:
                time.sleep(0.1)
                continue
            
            # البحث عن كلمة "Failed password" في السجل
            if "Failed password" in line:
                failed_attempts += 1
                print(f"⚠️ Suspicious Activity: Failed login attempt ({failed_attempts}/{THRESHOLD})")
                
                # إذا تجاوزنا الحد المسموح
                if failed_attempts >= THRESHOLD:
                    print("\n🚨 [ALERT] BRUTE FORCE ATTACK DETECTED! 🚨")
                    print(f"Evidence: {line.strip()}")
                    print("Action: Alerting SOC analyst...\n")
                    failed_attempts = 0 # إعادة تصفير العداد

if __name__ == "__main__":
    monitor_logs()
