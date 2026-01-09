from services.llm_service import generate_content

def generate_expertise_report(nc_code: str, valeur: float, flux: str) -> str:
    prompt = f"Expert Algérie. Analyse NC {nc_code}, Flux {flux}, Valeur {valeur} EUR. Calcule DD, TVA, TAPT et cite Sanitaire Y021."
    report = generate_content(prompt)
    return report
