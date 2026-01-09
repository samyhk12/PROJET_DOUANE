import os

APP_TITLE = "🤖 DutyFlow Pro - Expert Douane"

# Clés API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyAi7u1hhxtn6oVGKv76nz5VnvAeB2qC00E")

# Chemins fichiers
DOSSIER_OCR = r"C:\Users\USER\Downloads\ocrrr"
FICHIER_DAU_MODELE = os.path.join(DOSSIER_OCR, "exemplaire-dau-manuel.pdf")
