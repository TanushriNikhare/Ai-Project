@echo off
echo ===============================
echo Installing required packages...
echo ===============================

pip install flask pandas scikit-learn numpy

echo ===============================
echo Starting Flask server...
echo ===============================

python app.py

pause