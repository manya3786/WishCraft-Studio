WISHCRAFT STUDIO - PERSONAL EDITION
===================================

Windows par chalane ke steps:

1. ZIP extract karein.
2. Project folder ke andar PowerShell / CMD open karein.
3. Virtual environment banayein:
   python -m venv venv

4. Activate karein:
   PowerShell:
   .\venv\Scripts\Activate.ps1
   CMD:
   venv\Scripts\activate.bat

5. Packages install karein:
   python -m pip install --upgrade pip
   pip install -r requirements.txt

6. Database ready karein:
   python manage.py migrate

7. Owner login banayein (pehli baar only):
   python manage.py createsuperuser

8. Website start karein:
   python manage.py runserver

9. Browser mein kholein:
   http://127.0.0.1:8000/

USE:
- "Create your first greeting" par click karein.
- Occasion, recipient, title, message, letter aur optional music add karein.
- Photos/videos ek saath select kar sakte hain.
- Create hone par preview, share link aur QR code milenge.
- Greeting detail page se aur memories upload kar sakte hain.

PRIVACY:
- Dashboard, create page aur greeting-management pages ke liye owner login required hai.
- Pehli baar `python manage.py createsuperuser` chalakar owner account banayein.
- Greeting banate waqt "Access password" optional hai. Password set karne par visitor ko greeting dekhne se pehle password enter karna hoga.
- Greeting detail page se baad mein password set/change kar sakte hain.
- Password ko QR/link se alag share karein.
- Password blank chhodne par greeting link-only rahega; link jiske paas hoga woh dekh sakta hai.

IMPORTANT:
- QR/link ko doosre phone se internet par kholne ke liye project ko hosting par deploy karna zaroori hai.
- Local runserver link sirf aapke computer par kaam karega; public QR link ke liye hosting aur HTTPS domain chahiye.
- Hosting se pehle production settings (DEBUG=False, secret key, allowed hosts, HTTPS, secure media storage) configure karna zaroori hai.
- Development server ko public internet par expose na karein.
- Upload formats: common images and video files. Very large videos may need hosting/storage limits.
