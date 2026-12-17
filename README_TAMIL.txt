PROJECT: Intelligent Password Strength Classification Using Machine Learning

இந்த project என்ன செய்யும்?
User ஒரு sample password type செய்தால், Random Forest மற்றும் Logistic Regression
என்ற இரண்டு Machine Learning algorithms அதை Weak / Medium / Strong என்று classify செய்யும்.

தேவையானவை:
- Windows laptop
- Python 3
- Internet (முதல் முறை packages install செய்ய மட்டும்)

RUN செய்வது:
1. ZIP file-ஐ Extract செய்யவும்.
2. அந்த folder-ஐ open செய்யவும்.
3. Folder address bar-ல் cmd என்று type செய்து Enter அழுத்தவும்.
4. கீழே உள்ள commands-ஐ ஒவ்வொன்றாக run செய்யவும்:

   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python app.py

5. Browser-ல் http://127.0.0.1:5000 open செய்யவும்.
6. உங்கள் சொந்த real password-ஐ பயன்படுத்த வேண்டாம். Test password மட்டும் type செய்து
   Check Strength அழுத்தவும்.

PROJECT MODULES:
1. User Interface - HTML and CSS
2. Feature Extraction - password length, lowercase, uppercase, digits,
   special characters, unique characters ஆகியவற்றை கணக்கிடுதல்
3. Model Training - Random Forest மற்றும் Logistic Regression
4. Classification - Weak / Medium / Strong result காட்டுதல்

முக்கிய குறிப்பு:
இது கற்றுக்கொள்வதற்கான சிறிய demo project. இதில் பயன்படுத்திய dataset synthetic
(உதாரணமாக உருவாக்கப்பட்டது); real-world security tool அல்ல. Password-களை save செய்யாது.
