from services.llm_service import generate_content

def generate_dau_instructions(expertise_report: str, awb_text: str, invoice_text: str) -> str:
    prompt = f"""
        Basé sur ce rapport : {expertise_report}
        et ces documents : {awb_text} {invoice_text},
        génère les instructions de remplissage pour les cases du DAU (1, 2, 8, 15, 20, 22, 31, 33, 44, 47). 
        Présente-le sous forme de liste à puces claire comme un guide officiel.
    """
    instructions = generate_content(prompt)
    return instructions
