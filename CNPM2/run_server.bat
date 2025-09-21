
@echo off
title Run FastAPI Server
echo Starting FastAPI server...

uvicorn app.main:app --reload

pause
