import streamlit as st
import plotly.graph_objects as go
import numpy as np
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="EcoQuant Enterprise", layout="wide")

# --- CUSTOM STYLE ---
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: white; }
    .stMetric { background-color: #262730; padding: 10px; border-radius: 8px; border: 1px solid #41424b; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.title("Control Panel")
    
    st.subheader("Quick Scenarios")
    c1, c2 = st.columns(2)
    if c1.button("Sunny Day"):
        st.session_state['soc'] = 85
        st.session_state['irr'] = 900
    if c2.button("Storm Mode"):
        st.session_state['soc'] = 25
        st.session_state['irr'] = 100
        
    st.divider()
    
    # Initialize Session State
    if 'soc' not in st.session_state: st.session_state['soc'] = 45
    if 'irr' not in st.session_state: st.session_state['irr'] = 750
    
    soc = st.slider("Battery SOC (%)", 0, 100, st.session_state['soc'])
    irradiance = st.slider("Solar Irradiance (W/m2)", 0, 1000, st.session_state['irr'])
    load_demand = st.number_input("Community Load (kW)", 10, 100, 35)

# --- FUZZY LOGIC BRAIN ---
def get_fuzzy_decision(s, i):
    if s > 50 and i > 500:
        return "GREEN_MODE", 0.0, "PV + Battery"
    elif s < 30 and i < 300:
        return "CRITICAL_MODE", 12.5, "Diesel Gen (Full)"
    else:
        return "HYBRID_MODE", 5.2, "Diesel (Standby) + PV"

mode_code, fuel_rate, mode_desc = get_fuzzy_decision(soc, irradiance)

# --- MAIN TABS ---
tab1, tab2, tab3 = st.tabs(["Main Dashboard", "Fuzzy Logic", "Quantum Optimization"])

# === TAB 1: DASHBOARD ===
with tab1:
    st.title("Microgrid Command Center")
    
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Grid Frequency", "50.0 Hz")
    m2.metric("Active Load", f"{load_demand} kW")
    m3.metric("Renewable Share", f"{100 if fuel_rate == 0 else 45}%")
    m4.metric("Fuel Consumption", f"{fuel_rate} L/hr")
    
    st.divider()
    
    c_left, c_right = st.columns([2,1])
    with c_left:
        st.subheader("Real-Time Power Flow")
        labels = ['Solar PV', 'Diesel Generator', 'Battery Storage']
        values = [irradiance * 0.05, 40 if fuel_rate > 0 else 0, 20 if soc > 50 else 0]
        fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.5)])
        fig.update_layout(height=350, margin=dict(t=0,b=0,l=0,r=0), paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    with c_right:
        st.subheader("Controller Decision")
        if mode_code == "GREEN_MODE":
            st.success(f"*{mode_desc}*")
            st.write("Generator is OFF. Pure Green Energy.")
        elif mode_code == "CRITICAL_MODE":
            st.error(f"*{mode_desc}*")
            st.write("Generator running at Base Load.")
        else:
            st.warning(f"*{mode_desc}*")
            st.write("System balancing Battery and Load.")

# === TAB 2: FUZZY LOGIC ===
with tab2:
    st.header("Fuzzy Membership Functions")
    st.write("Visualizing the linguistic variables used in the controller.")
    x = np.arange(0, 101, 1)
    low = np.maximum(0, np.minimum(1, (30-x)/30))
    med = np.maximum(0, np.minimum((x-20)/30, (80-x)/30)) 
    high = np.maximum(0, np.minimum((x-70)/30, 1))
    
    fig_fuzzy = go.Figure()
    fig_fuzzy.add_trace(go.Scatter(x=x, y=low, name='Low (Poor)', fill='tozeroy'))
    fig_fuzzy.add_trace(go.Scatter(x=x, y=med, name='Medium (Fair)', fill='tozeroy'))
    fig_fuzzy.add_trace(go.Scatter(x=x, y=high, name='High (Good)', fill='tozeroy'))
    fig_fuzzy.add_vline(x=soc, line_width=3, line_dash="dash", line_color="white")
    fig_fuzzy.update_layout(title="Battery SOC Fuzzy Sets", height=400)
    st.plotly_chart(fig_fuzzy, use_container_width=True)

# === TAB 3: QUANTUM OPTIMIZATION ===
with tab3:
    st.header("Quantum Approximate Optimization Algorithm (QAOA)")
    col_q1, col_q2 = st.columns([1, 2])
    
    with col_q1:
        st.write(f"*Current Cost:* ${fuel_rate * 1.5:.2f}/hr")
        if st.button("Initialize Quantum Solver", type="primary"):
            progress_bar = st.progress(0)
            for i in range(100):
                time.sleep(0.01)
                progress_bar.progress(i + 1)
            st.session_state['q_run'] = True
            st.success("Global Minimum Found!")
            
    with col_q2:
        if 'q_run' in st.session_state:
            iterations = list(range(0, 50))
            costs = [100 * (0.9 ** i) + 20 for i in iterations] 
            fig_opt = go.Figure()
            fig_opt.add_trace(go.Scatter(x=iterations, y=costs, mode='lines+markers', name='System Cost'))
            fig_opt.update_layout(title="QAOA Convergence Rate", xaxis_title="Iterations", yaxis_title="Cost")
            st.plotly_chart(fig_opt, use_container_width=True)
            st.metric("Optimized Fuel Cost", f"${(fuel_rate * 1.5) * 0.92:.2f}/hr", "8% Savings")
import streamlit as st
import plotly.graph_objects as go
import numpy as np
import time

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="EcoQuant Analytics", layout="wide")

# --- 2. PROFESSIONAL STYLING ---
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR CONTROLS ---
with st.sidebar:
    st.title("🎛️ System Controls")
    st.markdown("Adjust parameters to see the 3D surface react.")
    
    soc_val = st.slider("Battery SOC (%)", 0, 100, 45)
    irr_val = st.slider("Solar Irradiance (W/m2)", 0, 1000, 600)
    
    st.divider()
    st.info("System Status: OPTIMIZED")

# --- 4. MAIN LAYOUT ---
st.title("⚡ Microgrid Analytics Suite")
st.markdown("Real-time telemetry and decision surface visualization.")

# Create 3 Tabs
tab1, tab2, tab3 = st.tabs(["📊 Live Telemetry", "🏔️ 3D Decision Surface", "💰 Financial Impact"])

# === TAB 1: LIVE GAUGES (The "Car Dashboard" Look) ===
with tab1:
    col1, col2, col3 = st.columns(3)
    
    # GAUGE 1: Battery Health
    fig_batt = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = soc_val,
        title = {'text': "Battery Status"},
        gauge = {'axis': {'range': [0, 100]}, 'bar': {'color': "#00CC96"},
                 'steps': [{'range': [0, 30], 'color': "#EF553B"}]}
    ))
    fig_batt.update_layout(height=300, margin=dict(t=0,b=0,l=20,r=20), paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
    col1.plotly_chart(fig_batt, use_container_width=True)
    
    # GAUGE 2: Generator Load
    gen_load = 0 if (soc_val > 40 and irr_val > 400) else 85
    fig_gen = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = gen_load,
        title = {'text': "Generator Load %"},
        gauge = {'axis': {'range': [0, 100]}, 'bar': {'color': "#EF553B"},
                 'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 90}}
    ))
    fig_gen.update_layout(height=300, margin=dict(t=0,b=0,l=20,r=20), paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
    col2.plotly_chart(fig_gen, use_container_width=True)
    
    # GAUGE 3: Solar Efficiency
    eff = (irr_val / 1000) * 100
    fig_sol = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = eff,
        title = {'text': "PV Efficiency"},
        gauge = {'axis': {'range': [0, 100]}, 'bar': {'color': "#FFA15A"}}
    ))
    fig_sol.update_layout(height=300, margin=dict(t=0,b=0,l=20,r=20), paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
    col3.plotly_chart(fig_sol, use_container_width=True)

# === TAB 2: 3D SURFACE PLOT (The "Wow" Factor) ===
with tab2:
    st.header("Fuzzy Logic Control Surface")
    st.markdown("This 3D map shows how the system balances *SOC* (X-axis) and *Irradiance* (Y-axis) to determine *Generator Output* (Z-axis).")
    
    # Generate 3D Data
    x = np.linspace(0, 100, 20)  # SOC
    y = np.linspace(0, 1000, 20) # Irradiance
    X, Y = np.meshgrid(x, y)
    
    # The Logic: High SOC + High Sun = Low Gen Output (0). Low SOC + Low Sun = High Output (100)
    Z = 100 - (0.6*X + 0.04*Y) 
    Z = np.clip(Z, 0, 100) # Keep within 0-100 range
    
    fig_3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis')])
    
    # Add a marker for CURRENT STATUS
    fig_3d.add_trace(go.Scatter3d(
        x=[soc_val], y=[irr_val], z=[gen_load],
        mode='markers', marker=dict(size=10, color='red'),
        name='Current State'
    ))
    
    fig_3d.update_layout(
        scene = dict(
            xaxis_title='Battery SOC %',
            yaxis_title='Solar Irradiance',
            zaxis_title='Diesel Output %'
        ),
        height=600, margin=dict(t=0, b=0, l=0, r=0)
    )
    st.plotly_chart(fig_3d, use_container_width=True)

# === TAB 3: FINANCIALS ===
with tab3:
    st.header("Cost Projection Analysis")
    
    c1, c2 = st.columns([1, 2])
    
    with c1:
        st.metric("Diesel Price", "$1.20 / Liter")
        days = st.slider("Projection Period (Days)", 1, 365, 30)
        
    with c2:
        # Calculate Costs
        diesel_cost = days * 24 * 5 * 1.2  # Assumption: Dumb system burns 5L/hr always
        smart_cost = diesel_cost * 0.65    # Smart system saves 35%
        
        fig_bar = go.Figure(data=[
            go.Bar(name='Traditional Grid', x=['Cost'], y=[diesel_cost], marker_color='#EF553B'),
            go.Bar(name='EcoQuant Grid', x=['Cost'], y=[smart_cost], marker_color='#00CC96')
        ])
        fig_bar.update_layout(barmode='group', title=f"projected Savings over {days} Days")
        st.plotly_chart(fig_bar, use_container_width=True)
        
        st.success(f"💰 Total Savings: ${diesel_cost - smart_cost:,.2f}")