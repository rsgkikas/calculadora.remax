import streamlit as st

st.set_page_config(page_title="REMAX Calc - Jéssica", page_icon="💰")

# Estilo para tornar o resultado mais "animado" e destacado
st.markdown("""
    <style>
    .resultado-final {
        background-color: #e11b22;
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 30px;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(225, 27, 34, 0.3);
    }
    .emoji-animado { font-size: 40px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 Calculadora da Jéssica")
st.subheader("Bons negócios e boas vendas!")

# 1) Valor da Casa (Inteiro por default)
valor_venda = st.number_input("Valor da Venda (€)", min_value=0, value=200000, step=5000)

# 2) Comissão da Agência com 5% por default
opcao_comissao = st.selectbox(
    "Comissão da Agência (%)",
    options=["5%", "4%", "3%", "Outros"],
    index=0  # Define o 5% como primeira opção selecionada
)

if opcao_comissao == "Outros":
    perc_agencia = st.number_input("Introduza a % personalizada:", min_value=0.0, value=5.0, step=0.1)
else:
    perc_agencia = float(opcao_comissao.replace("%", ""))

# Título alterado para "Escalão de comissão REMAX" (Inteiro)
perc_jessica = st.number_input("Escalão de comissão REMAX (%)", min_value=0, max_value=100, value=30, step=1)

# Papel no negócio
papel = st.radio("Papel no negócio:", ["Total (Angariação + Venda)", "Partilha (50%)"])

# 3) Intermediação de Crédito
st.divider()
intermediacao = st.checkbox("💸 Houve Intermediação de Crédito?")

if st.button("✨ CALCULAR GANHO FINAL ✨"):
    # Cálculos
    mult_papel = 1.0 if "Total" in papel else 0.5
    comissao_remax_total = valor_venda * (perc_agencia / 100)
    base_jessica = comissao_remax_total * mult_papel
    ganho_imobiliario = base_jessica * (perc_jessica / 100)

    ganho_credito = (0.004 * valor_venda) if intermediacao else 0.0
    total_acumulado = ganho_imobiliario + ganho_credito

    # Apresentação Animada
    st.balloons()  # Efeito de balões para celebrar o cálculo

    st.markdown("### Resumo dos teus Ganhos:")

    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Imobiliário:**\n\n{ganho_imobiliario:,.2f} €")

    with col2:
        if intermediacao:
            st.success(f"**Crédito (0.4%):**\n\n{ganho_credito:,.2f} €")
        else:
            st.warning("**Crédito:**\n\n0.00 €")

    # Bloco final animado
    st.markdown(f"""
        <div class="resultado-final">
            <div class="emoji-animado">💰✨</div>
            VALOR A RECEBER<br>
            {total_acumulado:,.2f} €
        </div>
        """, unsafe_allow_html=True)

    st.caption(f"Cálculo baseado em {perc_agencia}% de agência e {perc_jessica}% de escalão.")