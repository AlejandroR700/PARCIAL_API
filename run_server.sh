#!/bin/bash

# Script para iniciar el servidor FastAPI en el puerto 8000
/workspaces/PARCIAL_API/.venv/bin/uvicorn Main:app --reload --port 8000
