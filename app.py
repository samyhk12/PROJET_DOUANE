import streamlit as st
from PIL import Image

# ==============================
# CONFIG STREAMLIT
# ==============================
st.set_page_config(
    page_title="DutyFlow Pro - Expert Douane",
    layout="wide",
    page_icon="🤖"
)

# ==============================
# IMPORTS PROJET
# ==============================
from config.settings import APP_TITLE
from data.snowflake_client import init_snowflake_connection
from domain.classification import classify_product
from domain.expertise import generate_expertise_report
from domain.dau_mapping import generate_dau_instructions
from services.vision_service import image_to_description
from documents.pdf_reader import read_pdf_text
from documents.dau_generator import generate_dau_pdf

# ==============================
# SESSION STATE
# ==============================
if "conn" not in st.session_state:
    st.session_state.conn = None

if "product_description" not in st.session_state:
    st.session_state.product_description = None

if "selected_nc" not in st.session_state:
    st.session_state.selected_nc = None

if "expertise_report" not in st.session_state:
    st.session_state.expertise_report = None

# ==============================
# SIDEBAR - CONNEXION SNOWFLAKE
# ==============================
st.sidebar.title("🔐 Connexion Snowflake")
mfa_code = st.sidebar.text_input("Code MFA", type="password")

if mfa_code and st.session_state.conn is None:
    conn = init_snowflake_connection(mfa_code)
    if conn:
        st.session_state.conn = conn
        st.sidebar.success("✅ Connexion réussie")
    else:
        st.sidebar.error("❌ Échec de connexion")

# ==============================
# INTERFACE PRINCIPALE
# ==============================
st.title(APP_TITLE)

if st.session_state.conn is None:
    st.warning("⚠️ Veuillez vous connecter à Snowflake.")
    st.stop()

tab1, tab2, tab3 = st.tabs([
    "📸 Classification Produit",
    "⚖️ Expertise Douanière",
    "📑 Génération DAU"
])

# ==========================================================
# ONGLET 1 — CLASSIFICATION
# ==========================================================
with tab1:
    st.header("1. Identification & Classification Douanière")

    mode = st.radio(
        "Mode d’entrée",
        ["Analyse Image (IA)", "Saisie Manuelle"]
    )

    if mode == "Analyse Image (IA)":
        image_file = st.file_uploader(
            "Importer une image du produit",
            type=["jpg", "jpeg", "png"]
        )

        if image_file:
            image = Image.open(image_file).convert("RGB")
            st.image(image, width=300)

            if st.button("🔍 Analyser l’image"):
                with st.spinner("Analyse IA en cours..."):
                    description = image_to_description(image)
                    st.session_state.product_description = description
                    st.success("Description générée")
                    st.write(description)

    else:
        text_input = st.text_input("Description du produit")
        if st.button("Valider"):
            st.session_state.product_description = text_input

    if st.session_state.product_description:
        st.divider()
        st.subheader("Résultats de classification")

        results = classify_product(
            description=st.session_state.product_description,
            conn=st.session_state.conn
        )

        if not results:
            st.warning("Aucun code NC pertinent trouvé.")
        else:
            for code, desc, score in results:
                st.success(f"🔢 Code NC : {code} ({score}%)")
                st.write(desc)
                if st.button(f"Choisir {code}", key=code):
                    st.session_state.selected_nc = code

# ==========================================================
# ONGLET 2 — EXPERTISE
# ==========================================================
with tab2:
    st.header("2. Expertise Réglementaire & Taxes")

    nc_code = st.text_input(
        "Code NC retenu",
        value=st.session_state.selected_nc or ""
    )

    valeur = st.number_input("Valeur en EUR", value=8000)
    flux = st.selectbox("Type de flux", ["IMPORT", "EXPORT"])

    if st.button("⚖️ Lancer l’expertise"):
        if not nc_code:
            st.error("Veuillez sélectionner un code NC.")
        else:
            with st.spinner("Analyse réglementaire..."):
                report = generate_expertise_report(
                    nc_code=nc_code,
                    valeur=valeur,
                    flux=flux
                )
                st.session_state.expertise_report = report
                st.markdown(report)

# ==========================================================
# ONGLET 3 — DAU
# ==========================================================
with tab3:
    st.header("3. Remplissage Automatisé du DAU")

    awb_file = st.file_uploader("AWB (PDF)", type=["pdf"])
    invoice_file = st.file_uploader("Facture (PDF)", type=["pdf"])

    if awb_file and invoice_file and st.session_state.expertise_report:
        if st.button("🚀 Générer le DAU"):
            with st.spinner("Préparation du DAU..."):
                awb_text = read_pdf_text(awb_file)
                invoice_text = read_pdf_text(invoice_file)

                instructions = generate_dau_instructions(
                    expertise_report=st.session_state.expertise_report,
                    awb_text=awb_text,
                    invoice_text=invoice_text
                )

                st.subheader("📍 Instructions Officielles DAU")
                st.info(instructions)

                pdf_buffer = generate_dau_pdf(instructions)

                if pdf_buffer:
                    st.download_button(
                        "📥 Télécharger le DAU rempli",
                        data=pdf_buffer,
                        file_name="DAU_FINAL.pdf",
                        mime="application/pdf"
                    )

# ==============================
# FOOTER
# ==============================
st.caption("DutyFlow Pro — Système Expert Douanier IA")
