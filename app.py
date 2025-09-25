
import streamlit as st

st.title("💶 Simulador de impuestos trimestrales (Autónomos)")

ingresos = st.number_input("Ingresos base imponible (€)", value=1520.0, step=100.0)
tipo_iva = st.selectbox("Tipo de IVA facturado", [0.10, 0.21], index=0)
iva_repercutido = ingresos * tipo_iva

irpf_inicial = ingresos * 0.20
total_inicial = iva_repercutido + irpf_inicial

st.subheader("📌 Sin gastos deducibles")
st.write(f"IVA repercutido: {iva_repercutido:.2f} €")
st.write(f"IRPF (20%): {irpf_inicial:.2f} €")
st.write(f"**Total impuestos: {total_inicial:.2f} €**")

st.subheader("🧾 Gastos deducibles (introduce base imponible)")
gasto_total = st.number_input("Gastos totales (€)", value=0.0, step=50.0)

iva_soportado = gasto_total * 0.21
iva_final = iva_repercutido - iva_soportado
irpf_final = (ingresos - gasto_total) * 0.20
total_final = iva_final + irpf_final

st.subheader("📊 Con gastos deducibles")
st.write(f"IVA soportado de gastos: {iva_soportado:.2f} €")
st.write(f"IVA a ingresar: {iva_final:.2f} €")
st.write(f"IRPF a pagar: {irpf_final:.2f} €")
st.write(f"**Total impuestos: {total_final:.2f} €**")

ahorro = total_inicial - total_final
st.success(f"🎯 Ahorro fiscal total gracias a los gastos: {ahorro:.2f} €")
