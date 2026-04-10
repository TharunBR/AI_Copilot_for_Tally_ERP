@echo off
echo ========================================
echo   TallyAI Premium - Quick Start
echo ========================================
echo.

echo Creating demo user account...
python create_demo_user.py
echo.

echo Starting premium app...
echo.
echo Login with:
echo   Username: demo
echo   Password: demo123
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run app_premium.py
