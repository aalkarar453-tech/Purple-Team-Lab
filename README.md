# Purple Team Lab: Brute Force Simulation & Detection 🛡️⚔️

مشروع عملي يوضح تقاطع الأمن الهجومي (Red Team) والدفاع الأمني (Blue Team) في بيئة معزولة (Kali Linux).

## 🎯 الهدف من المشروع
بناء فهم عملي لكيفية تنفيذ هجوم تخمين كلمات المرور (Brute Force) على خدمة SSH، وكيفية اكتشافه فوراً من خلال مراقبة سجلات النظام (Log Analysis) كأنك تعمل في مركز عمليات أمنية (SOC).

## 🏗️ مكونات المشروع
*   **`red_attack_sim.py` (Red Team):** سكربت بلغة Python يحاكي هجوم Brute Force ضد خدمة SSH محلية (127.0.0.1) باستخدام مكتبة `paramiko`.
*   **`blue_detector.py` (Blue Team):** سكربت دفاعي يراقب سجلات المصادقة (`/var/log/auth.log`)، ويطبق قاعدة كشف (Detection Rule) لإطلاق تنبيه عند تكرار محاولات الدخول الفاشلة.

## ⚙️ بيئة العمل
*   **نظام التشغيل:** Kali Linux.
*   **لغة البرمجة:** Python 3.
*   **المكتبات:** `paramiko` (للاتصال بـ SSH).

![Demo Screenshot](https://raw.githubusercontent.com/aalkarar453-tech/Purple-Team-Lab/main/demo_screenshot.png)

## 🚀 كيفية التشغيل
1. تثبيت المتطلبات:
   ```bash
   pip install -r requirements.txt
