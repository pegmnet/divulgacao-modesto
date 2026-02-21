import streamlit as st

# --- CONFIGURAÇÕES E DADOS FIXOS ---
DATA = {
    "DDA": {
        "nome": "Diálogos de Direito Administrativo (DDA)",
        "playlist": "https://www.youtube.com/playlist?list=PL8XZVSdhHJuS2RpNTjxqUruizZ-ZBvXqz_",
        "hashtags": "#DireitoAdministrativo #DDA #PauloModesto #GestaoPublica",
        "cor": "#1E3A8A"
    },
    "JD": {
        "nome": "Jurisprudência em Debate",
        "playlist": "https://www.youtube.com/playlist?list=PL8XZVSdhHJuSx-ZvXAEx5jKvN6zuHOevT",
        "hashtags": "#DireitoAdministrativo #Jurisprudencia #STF #STJ #PauloModesto",
        "cor": "#B91C1C"
    }
}

LINKS_GERAIS = {
    "spotify": "https://abre.ai/spotify-dialogos",
    "youtube_canal": "https://abre.ai/youtube-dda",
    "aviso": "Conteúdo educacional gerado por IA com curadoria humana. Não substitui a leitura do material original."
}

# --- INTERFACE ---
st.set_page_config(page_title="Gerador PM Modesto", page_icon="⚖️")

st.title("⚖️ Gerador de Divulgação - Prof. Paulo Modesto")
st.markdown("Converta descrições do YouTube em posts para redes sociais.")

with st.sidebar:
    st.header("Configurações")
    tipo = st.radio("Tipo de Podcast:", ["Auto-detectar", "DDA", "Jurisprudência em Debate"])
    st.info("O app usa os links fixos das playlists e canais do Prof. Paulo Modesto.")

# Inputs
link_video = st.text_input("🔗 Link do Episódio (YouTube):", placeholder="https://youtu.be/...")
descricao_formal = st.text_area("📄 Descrição Formal (copie da página do vídeo):", height=250)

if st.button("🚀 Gerar Divulgação"):
    if not link_video or not descricao_formal:
        st.warning("Por favor, preencha o link e a descrição.")
    else:
        # Lógica de Detecção
        if tipo == "Auto-detectar":
            chave = "JD" if "Jurisprudência" in descricao_formal or "Debate" in descricao_formal else "DDA"
        else:
            chave = "DDA" if tipo == "DDA" else "JD"
        
        info = DATA[chave]
        
        # Processamento simples do texto para os posts
        resumo = descricao_formal.split('\n')[0] # Pega a primeira linha como título
        
        st.success(f"Posts gerados para: **{info['nome']}**")
        
        tab1, tab2, tab3 = st.tabs(["LinkedIn (Profissional)", "Instagram (Engajamento)", "WhatsApp (Direto)"])

        with tab1:
            texto_li = f"""⚖️ **NOVO EPISÓDIO: {info['nome']}**

{descricao_formal[:500]}...

Confira a análise completa conduzida com o auxílio de IA e a curadoria rigorosa do Prof. Paulo Modesto (UFBA). Um conteúdo essencial para pesquisadores e profissionais do Direito Público.

📺 **Assista agora:** {link_video}
📚 **Playlist Completa:** {info['playlist']}
🎙️ **Siga no Spotify:** {LINKS_GERAIS['spotify']}

_{LINKS_GERAIS['aviso']}_

{info['hashtags']}"""
            st.text_area("Copiar LinkedIn:", texto_li, height=400)

        with tab2:
            texto_ig = f"""Novidade no Canal! 🎙️⚖️

O projeto {info['nome']} acaba de lançar mais um debate imperdível. 

Neste episódio: {resumo}

Acompanhe a aplicação da Inteligência Artificial a serviço do ensino jurídico de qualidade, sob coordenação do Prof. Paulo Modesto.

🔗 **Link no Perfil (Linktree) ou acesse:** {link_video}

{info['hashtags']} #Direito #IAJuridica

_{LINKS_GERAIS['aviso']}_"""
            st.text_area("Copiar Instagram:", texto_ig, height=400)

        with tab3:
            texto_wa = f"""*NOVO VÍDEO - PROF. PAULO MODESTO* ⚖️🚀

*{info['nome']}*
Episódio: {resumo}

Assista agora no YouTube:
👉 {link_video}

Confira também a playlist completa:
🔗 {info['playlist']}

_Projeto de IA com curadoria acadêmica._"""
            st.text_area("Copiar WhatsApp:", texto_wa, height=300)

st.markdown("---")
st.caption("Desenvolvido para Gestão de Conteúdo - Prof. Paulo Modesto")