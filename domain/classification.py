import re
from services.translation_service import translate_to_fr

def classify_product(description: str, conn):
    try:
        description_fr = translate_to_fr(description)

        # Nettoyage des mots inutiles
        polluants = r'\b(blanc|blanche|noir|noire|bleu|rouge|surface|fond|plan|debout|assis|avec|sur|dans|une|des|est|écologique|paire|photo|stock|dessus|vierge|étiquette|box|in)\b'
        nettoyage = re.sub(polluants, '', description_fr, flags=re.IGNORECASE).strip()
        mots_cles = [m.lower() for m in nettoyage.split() if len(m) > 2]

        if not mots_cles:
            return []

        sujet_1 = mots_cles[0]
        sujet_2 = mots_cles[1] if len(mots_cles) > 1 else None

        if sujet_2:
            score_sql = f"(CASE WHEN DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_1}%' AND DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_2}%' THEN 30 WHEN DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_1}%' THEN 10 WHEN DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_2}%' THEN 5 ELSE 0 END) as TOTAL_SCORE"
            condition_where = f"DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_1}%' OR DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_2}%'"
            score_max = 30
        else:
            score_sql = f"(CASE WHEN DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_1}%' THEN 10 ELSE 0 END) as TOTAL_SCORE"
            condition_where = f"DESCRIPTION_HIERARCHIQUE ILIKE '%{sujet_1}%'"
            score_max = 10

        query = f"""
            SELECT DISTINCT CODE_NC_TARIC, DESCRIPTION_HIERARCHIQUE, {score_sql}
            FROM NOMENCLATURE_EXPERTE_2025
            WHERE {condition_where}
            ORDER BY TOTAL_SCORE DESC, LENGTH(DESCRIPTION_HIERARCHIQUE) ASC
            LIMIT 5
        """

        cur = conn.cursor()
        cur.execute(query)
        resultats = cur.fetchall()

        # Normalisation pour pourcentage
        normalized_results = [(r[0], r[1], round((r[2] / score_max) * 100)) for r in resultats]
        return normalized_results
    except Exception as e:
        print("Erreur classification:", e)
        return []
