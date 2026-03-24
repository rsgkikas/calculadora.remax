import streamlit as st

st.set_page_config(page_title="REMAX Calc - Jéssica", page_icon="💰")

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
    .hint {
        font-size: 12px;
        color: #888;
        margin-top: -10px;
        margin-bottom: 10px;
    }

    /* Animação de dinheiro */
    .money-rain {
        position: fixed;
        top: 0; left: 0;
        width: 100vw; height: 100vh;
        pointer-events: none;
        z-index: 9999;
        overflow: hidden;
    }
    .money-bill {
        position: absolute;
        top: -60px;
        animation: fall linear forwards;
        opacity: 0.9;
    }
    @keyframes fall {
        0%   { transform: translateY(0px) rotate(0deg); opacity: 1; }
        80%  { opacity: 1; }
        100% { transform: translateY(110vh) rotate(720deg); opacity: 0; }
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 Calculadora da Jéssica")

# 1) Valor da Venda
valor_venda = st.number_input("Valor da Venda (€)", min_value=0, value=200000, step=5000)

# 2) Tipo de Comissão
st.divider()
tipo_comissao = st.radio(
    "Tipo de Comissão:",
    ["Percentual (% do valor de venda)", "Teto Fixo (valor fixo acordado)"]
)

if tipo_comissao == "Percentual (% do valor de venda)":
    opcao_comissao = st.selectbox(
        "Comissão da Agência (%)",
        options=["5%", "4%", "3%", "Outros"],
        index=0
    )
    if opcao_comissao == "Outros":
        perc_agencia = st.number_input("Introduza a % personalizada:", min_value=0.0, value=5.0, step=0.1)
    else:
        perc_agencia = float(opcao_comissao.replace("%", ""))
    comissao_agencia_total = valor_venda * (perc_agencia / 100)
    st.markdown(f"<div class='hint'>Comissão total da agência: <b>{comissao_agencia_total:,.2f} €</b></div>", unsafe_allow_html=True)
else:
    comissao_agencia_total = st.number_input("Valor fixo de comissão (€)", min_value=0.0, value=5000.0, step=100.0)
    perc_agencia = None

# 3) Escalão REMAX
perc_jessica = st.number_input("Escalão de comissão REMAX (%)", min_value=0, max_value=100, value=30, step=1)

# 4) Papel no negócio — Partilha como default e em primeiro lugar
papel = st.radio(
    "Papel no negócio:",
    ["Partilha (50%)", "Total (Angariação + Venda)"],
    index=0
)

# 5) Intermediação de Crédito
st.divider()
intermediacao = st.checkbox("💸 Houve Intermediação de Crédito?")

valor_financiado = 0.0

if intermediacao:
    tipo_financiamento = st.radio(
        "Como queres introduzir o valor financiado?",
        ["Percentagem do imóvel (%)", "Valor absoluto (€)"],
        horizontal=True
    )

    if tipo_financiamento == "Percentagem do imóvel (%)":
        perc_financiamento = st.number_input(
            "% do valor do imóvel que será financiada:",
            min_value=0.0, max_value=100.0, value=90.0, step=1.0
        )
        valor_financiado = valor_venda * (perc_financiamento / 100)
        st.markdown(
            f"<div class='hint'>Valor financiado estimado: <b>{valor_financiado:,.2f} €</b></div>",
            unsafe_allow_html=True
        )
    else:
        valor_financiado = st.number_input(
            "Valor absoluto financiado (€):",
            min_value=0.0, value=round(valor_venda * 0.9, 2), step=1000.0
        )
        if valor_venda > 0:
            perc_equiv = (valor_financiado / valor_venda) * 100
            st.markdown(
                f"<div class='hint'>Equivale a <b>{perc_equiv:.1f}%</b> do valor do imóvel</div>",
                unsafe_allow_html=True
            )

# 6) Calcular
if st.button("✨ CALCULAR GANHO FINAL ✨"):
    mult_papel = 0.5 if "Partilha" in papel else 1.0

    base_jessica = comissao_agencia_total * mult_papel
    ganho_imobiliario = base_jessica * (perc_jessica / 100)

    ganho_credito = (0.004 * valor_financiado) if intermediacao else 0.0
    total_acumulado = ganho_imobiliario + ganho_credito

    # Animação de chuva de dinheiro
    emojis = ["💵", "💴", "💶", "💸", "💰"]
    bills = "".join([
        f'<div class="money-bill" style="left:{(i*7+13)%97}%;animation-duration:{1.5 + (i*0.3)%2}s;animation-delay:{(i*0.17)%1.5}s;font-size:{28 + (i*5)%20}px;">{emojis[i % len(emojis)]}</div>'
        for i in range(40)
    ])
    st.markdown(f'<div class="money-rain">{bills}</div>', unsafe_allow_html=True)

    st.markdown("### Resumo dos teus Ganhos:")

    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Imobiliário:**\n\n{ganho_imobiliario:,.2f} €")
    with col2:
        if intermediacao:
            st.success(f"**Crédito (0.4%):**\n\n{ganho_credito:,.2f} €")
        else:
            st.warning("**Crédito:**\n\n0.00 €")

    st.markdown(f"""
        <div class="resultado-final">
            <div class="emoji-animado">💰✨</div>
            VALOR A RECEBER<br>
            {total_acumulado:,.2f} €
        </div>
        """, unsafe_allow_html=True)

    if tipo_comissao == "Percentual (% do valor de venda)":
        caption = f"Cálculo baseado em {perc_agencia}% de agência e {perc_jessica}% de escalão."
    else:
        caption = f"Cálculo baseado em teto fixo de {comissao_agencia_total:,.2f} € e {perc_jessica}% de escalão."

    if intermediacao:
        caption += f" Crédito sobre financiamento de {valor_financiado:,.2f} €."

    st.caption(caption)