import streamlit as st
import math

st.set_page_config(page_title="Algae Wealth + Turbine System", layout="wide")
st.title("🌊🐟🌱 Algae Wealth + Fish-Turbine-Algae System")
st.video("https://www.w3schools.com/html/mov_bbb.mp4")
st.markdown("**By Oluyomi Abayomi | Day 2 Repo | Real System - 10m Head, 1000L/s**")

tab1, tab2, tab3, tab4 = st.tabs(["⚡ Turbine Calculator", "🌱 Algae Business", "🐟 Fish-Turbine Loop", "🔌 Transformer & Dam"])

with tab1:
    st.header("10m / 1000L/s Turbine - Real Calculator")
    col1, col2 = st.columns(2)
    with col1:
        head = st.slider("Head (m)", 1, 20, 10)
        flow_lps = st.slider("Flow (L/s)", 100, 2000, 1000)
        eff = st.slider("Efficiency %", 50, 90, 80) / 100
    with col2:
        Q = flow_lps / 1000
        P_theo = 1000 * 9.81 * Q * head / 1000
        P_usable = P_theo * eff
        st.metric("Theoretical Power", f"{P_theo:.1f} kW")
        st.metric("Usable Power", f"{P_usable:.1f} kW")
        st.metric("Homes Powered (2kW each)", f"{int(P_usable/2)} homes")
        st.metric("Monthly Energy", f"{P_usable*24*30:,.0f} kWh")
    st.info("Recommended: Crossflow Turbine | Runner 300mm | 500 RPM | Generator 80kVA")
    st.video("https://www.youtube.com/watch?v=example-crossflow-turbine")

with tab2:
    st.header("Algae Business - Pond to Profit")
    pond = st.slider("Pond Size (m²)", 10, 1000, 100)
    harvest = pond * 0.15  # kg dry per day per 100m2 approx
    cost = harvest * 10000
    revenue = harvest * 30000
    c1, c2, c3 = st.columns(3)
    c1.metric("Daily Harvest (dry)", f"{harvest:.1f} kg")
    c2.metric("Daily Cost", f"₦{cost:,.0f}")
    c3.metric("Daily Profit", f"₦{revenue-cost:,.0f}")
    st.selectbox("Product", ["Spirulina Powder", "Chlorella Tablets", "Fish Feed", "Fertilizer", "Biodiesel"])
    st.markdown("**Value Chain:** Pond -> Harvest (cloth filter) -> Dry (solar dryer) -> Grind -> Pack 100g -> Sell ₦3,000-₦4,000")

with tab3:
    st.header("Fish - Turbine - Algae Closed Loop")
    st.markdown("""
    **1.** Fish Pond (Top) -> **2.** Header Tank 10m -> **3.** Turbine 60kW -> **4.** Tailrace
    **5.** Pump returns 30% water -> **6.** Waste water to Algae Pond
    **7.** Algae -> Fish Feed + Fertilizer -> Back to Fish + Farm
    """)
    st.image("https://images.unsplash.com/photo-1544551763-46a013bb70d5", caption="Fish Pond + Dam System")
    fish = st.slider("Fish Stock", 100, 5000, 1000)
    st.write(f"Feed needed per day: {fish*0.02:.0f} kg | Algae can replace: {fish*0.02*0.25:.0f} kg (25%) | You save ₦{fish*0.02*0.25*1500:,.0f}/day")

with tab4:
    st.header("Step-Up Transformer + Dam")
    gen_v = st.selectbox("Generator Output", ["220V", "400V"])
    st.markdown(f"**{gen_v} -> Step-Up -> 11kV -> 1km Cable -> Step-Down -> 220V House**")
    st.warning("Protection: MCCB 125A | Earth <5 ohm | Surge Arrester | Lightning Arrester")
    st.image("https://images.unsplash.com/photo-1473341304170-971dccb5ac1e", caption="Dam + Power Distribution")
    st.video("https://www.youtube.com/watch?v=example-micro-hydro-dam")
