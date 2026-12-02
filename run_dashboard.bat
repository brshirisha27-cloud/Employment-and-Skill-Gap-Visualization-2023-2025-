@echo off
title Launching Employment & Skill-Gap Visualization Dashboard
echo ===================================================
echo Starting Streamlit Dashboard for BMSCE DEV Project
echo ===================================================
echo.
echo Installing / checking requirements...
pip install -r requirements.txt
echo.
echo Launching Web Dashboard on local network...
echo On this computer, open: http://localhost:8501
echo.
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
pause
