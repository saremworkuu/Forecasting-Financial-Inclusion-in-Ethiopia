"""Ethiopia Financial Inclusion Forecast Dashboard."""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Ethiopia FI Forecast",
    page_icon="🇪🇹",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1e3a5f;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #0066cc;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    """Load all required data files."""
    project_root = Path(__file__).parent.parent
    processed_dir = project_root / "data" / "processed"
    
    # Load enriched dataset
    df = pd.read_csv(processed_dir / "ethiopia_fi_unified_data_enriched.csv")
    
    # Load forecasts
    try:
        forecasts = pd.read_csv(processed_dir / "forecasts_2025_2027.csv")
    except:
        # Create sample forecasts if file doesn't exist
        forecasts = create_sample_forecasts()
    
    return df, forecasts

def create_sample_forecasts():
    """Create sample forecast data for demonstration."""
    years = [2025, 2026, 2027]
    data = []
    for year in years:
        data.append({
            'Year': year,
            'Indicator': 'ACC_OWNERSHIP',
            'Baseline_Forecast': 52.1 + (year - 2025) * 3.1,
            'Event_Augmented_Forecast': 53.5 + (year - 2025) * 3.7,
            'Optimistic_Forecast': 55.4 + (year - 2025) * 5.4,
            'Pessimistic_Forecast': 51.6 + (year - 2025) * 2.0,
        })
        data.append({
            'Year': year,
            'Indicator': 'ACC_MM_ACCOUNT',
            'Baseline_Forecast': 12.1 + (year - 2025) * 2.7,
            'Event_Augmented_Forecast': 14.6 + (year - 2025) * 5.2,
            'Optimistic_Forecast': 17.1 + (year - 2025) * 7.7,
            'Pessimistic_Forecast': 12.1 + (year - 2025) * 2.7,
        })
    return pd.DataFrame(data)

# Load data
df, forecasts = load_data()

# Sidebar navigation
st.sidebar.title("🇪🇹 Ethiopia FI Forecast")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    ["Overview", "Trends", "Forecasts", "Inclusion Projections"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info("""
This dashboard presents forecasts for Ethiopia's financial inclusion indicators (2025-2027).

**Key Metrics:**
- Account Ownership Rate
- Mobile Money Account Penetration
- Digital Payment Usage

**Data Sources:**
- Global Findex Database
- Operator Reports (Telebirr, M-Pesa)
- National Bank of Ethiopia
""")

# Main content
if page == "Overview":
    st.markdown('<h1 class="main-header">Financial Inclusion Overview</h1>', unsafe_allow_html=True)
    
    # Key metrics cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Account Ownership (2024)",
            value="49%",
            delta="+3pp vs 2021",
            help="Percentage of adults with bank or mobile money account"
        )
    
    with col2:
        st.metric(
            label="Mobile Money Accounts (2024)",
            value="9.45%",
            delta="+4.75pp vs 2021",
            help="Percentage of adults with mobile money account"
        )
    
    with col3:
        st.metric(
            label="P2P/ATM Crossover Ratio",
            value="1.08",
            delta="Historic milestone",
            help="P2P transactions surpassed ATM in 2024"
        )
    
    with col4:
        st.metric(
            label="4G Coverage (2025)",
            value="70.8%",
            delta="+33.3pp vs 2023",
            help="Population with 4G network coverage"
        )
    
    st.markdown("---")
    
    # Growth highlights
    st.subheader("📈 Growth Highlights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>Account Ownership Growth</h3>
            <ul>
                <li>2014-2017: +13pp (rapid expansion)</li>
                <li>2017-2021: +11pp (continued growth)</li>
                <li>2021-2024: +3pp (deceleration)</li>
            </ul>
            <p><strong>Key Insight:</strong> Growth slowed despite 65M+ mobile money accounts opened</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>Mobile Money Growth</h3>
            <ul>
                <li>2021: 4.7% (Telebirr launch year)</li>
                <li>2024: 9.45% (doubled in 3 years)</li>
                <li>Telebirr: 54.84M users</li>
                <li>M-Pesa: 10.8M users</li>
            </ul>
            <p><strong>Key Insight:</strong> Competition driving rapid adoption</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Key insights
    st.subheader("💡 Key Insights")
    
    st.markdown("""
    <div class="insight-box">
        <h4>1. Account Ownership Growth Deceleration</h4>
        <p>Despite massive mobile money expansion (65M+ accounts), account ownership grew only +3pp (2021-2024), 
        compared to +11pp (2017-2021). Possible explanations: survey methodology gaps, urban-rural divide, 
        or mobile money accounts not converting to formal account ownership.</p>
    </div>
    
    <div class="insight-box">
        <h4>2. P2P Digital Payments Surpass ATM</h4>
        <p>P2P transactions grew 158% YoY (49.7M → 128.3M) while ATM transactions grew only 26%. 
        This historic milestone indicates Ethiopia has crossed the digital divide for basic payments.</p>
    </div>
    
    <div class="insight-box">
        <h4>3. Persistent Gender Gap</h4>
        <p>Women hold only 14% of mobile money accounts, with an 18pp gender gap in account ownership. 
        Despite overall growth, women are being left behind in the digital financial transformation.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Event timeline
    st.subheader("📅 Recent Major Events")
    
    events_data = [
        {"Event": "Telebirr Launch", "Date": "May 2021", "Impact": "First major MM service"},
        {"Event": "Safaricom Entry", "Date": "Aug 2022", "Impact": "End of state monopoly"},
        {"Event": "M-Pesa Launch", "Date": "Aug 2023", "Impact": "Second MM entrant"},
        {"Event": "Fayda Rollout", "Date": "Jan 2024", "Impact": "Digital ID system"},
        {"Event": "P2P Crossover", "Date": "Oct 2024", "Impact": "Digital > cash"},
    ]
    
    events_df = pd.DataFrame(events_data)
    st.table(events_df)

elif page == "Trends":
    st.markdown('<h1 class="main-header">Historical Trends Analysis</h1>', unsafe_allow_html=True)
    
    # Filter data
    observations = df[df['record_type'] == 'observation'].copy()
    observations['year'] = pd.to_datetime(observations['observation_date'], errors='coerce').dt.year
    
    # Account ownership trend
    st.subheader("Account Ownership Trajectory (2014-2024)")
    
    acc_ownership = observations[observations['indicator_code'] == 'ACC_OWNERSHIP'].copy()
    acc_ownership = acc_ownership[acc_ownership['gender'] == 'all'].sort_values('year')
    
    fig_acc = go.Figure()
    fig_acc.add_trace(go.Scatter(
        x=acc_ownership['year'],
        y=acc_ownership['value_numeric'],
        mode='lines+markers',
        name='Account Ownership',
        line=dict(color='#2c3e50', width=3),
        marker=dict(size=10)
    ))
    
    # Add NFIS-II target
    fig_acc.add_hline(y=70, line_dash="dash", line_color="red", 
                     annotation_text="NFIS-II 2025 Target: 70%")
    
    fig_acc.update_layout(
        title="Account Ownership Rate (2014-2024)",
        xaxis_title="Year",
        yaxis_title="Account Ownership (%)",
        hovermode='x unified',
        height=400
    )
    
    st.plotly_chart(fig_acc, use_container_width=True)
    
    # Mobile money trend
    st.subheader("Mobile Money Account Penetration (2021-2024)")
    
    mm_accounts = observations[observations['indicator_code'] == 'ACC_MM_ACCOUNT'].copy()
    mm_accounts = mm_accounts.sort_values('year')
    
    fig_mm = go.Figure()
    fig_mm.add_trace(go.Scatter(
        x=mm_accounts['year'],
        y=mm_accounts['value_numeric'],
        mode='lines+markers',
        name='Mobile Money Accounts',
        line=dict(color='#9b59b6', width=3),
        marker=dict(size=10)
    ))
    
    # Add event markers
    fig_mm.add_vline(x=2021, line_dash="dash", line_color="blue", 
                    annotation_text="Telebirr Launch")
    fig_mm.add_vline(x=2023, line_dash="dash", line_color="green", 
                    annotation_text="M-Pesa Launch")
    
    fig_mm.update_layout(
        title="Mobile Money Account Ownership (2021-2024)",
        xaxis_title="Year",
        yaxis_title="Mobile Money Account Ownership (%)",
        hovermode='x unified',
        height=400
    )
    
    st.plotly_chart(fig_mm, use_container_width=True)
    
    # P2P vs ATM transactions
    st.subheader("P2P vs ATM Transaction Growth")
    
    p2p_data = observations[observations['indicator_code'] == 'USG_P2P_COUNT'].copy()
    atm_data = observations[observations['indicator_code'] == 'USG_ATM_COUNT'].copy()
    
    if len(p2p_data) > 0 and len(atm_data) > 0:
        p2p_data['year'] = pd.to_datetime(p2p_data['observation_date'], errors='coerce').dt.year
        atm_data['year'] = pd.to_datetime(atm_data['observation_date'], errors='coerce').dt.year
        
        fig_transactions = go.Figure()
        fig_transactions.add_trace(go.Scatter(
            x=p2p_data['year'],
            y=p2p_data['value_numeric'] / 1e6,
            mode='lines+markers',
            name='P2P Transactions',
            line=dict(color='#27ae60', width=3),
            marker=dict(size=10)
        ))
        fig_transactions.add_trace(go.Scatter(
            x=atm_data['year'],
            y=atm_data['value_numeric'] / 1e6,
            mode='lines+markers',
            name='ATM Transactions',
            line=dict(color='#e74c3c', width=3),
            marker=dict(size=10)
        ))
        
        fig_transactions.update_layout(
            title="P2P vs ATM Transaction Growth (millions)",
            xaxis_title="Fiscal Year",
            yaxis_title="Transaction Count (millions)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig_transactions, use_container_width=True)
    
    # Infrastructure trends
    st.subheader("Infrastructure Enablers")
    
    infra_indicators = ['ACC_4G_COV', 'ACC_FAYDA']
    infra_data = observations[observations['indicator_code'].isin(infra_indicators)].copy()
    infra_data['year'] = pd.to_datetime(infra_data['observation_date'], errors='coerce').dt.year
    
    if len(infra_data) > 0:
        fig_infra = go.Figure()
        
        for indicator in infra_indicators:
            indicator_data = infra_data[infra_data['indicator_code'] == indicator].sort_values('year')
            if indicator == 'ACC_4G_COV':
                fig_infra.add_trace(go.Scatter(
                    x=indicator_data['year'],
                    y=indicator_data['value_numeric'],
                    mode='lines+markers',
                    name='4G Coverage (%)',
                    line=dict(width=3),
                    marker=dict(size=10)
                ))
            else:
                fig_infra.add_trace(go.Scatter(
                    x=indicator_data['year'],
                    y=indicator_data['value_numeric'] / 1e6,
                    mode='lines+markers',
                    name='Fayda ID (millions)',
                    line=dict(width=3),
                    marker=dict(size=10)
                ))
        
        fig_infra.update_layout(
            title="Infrastructure Growth (4G Coverage & Digital ID)",
            xaxis_title="Year",
            yaxis_title="Value",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig_infra, use_container_width=True)

elif page == "Forecasts":
    st.markdown('<h1 class="main-header">Financial Inclusion Forecasts (2025-2027)</h1>', unsafe_allow_html=True)
    
    # Forecast selector
    forecast_type = st.selectbox(
        "Select Indicator",
        ["Account Ownership", "Mobile Money Accounts"],
        key="forecast_indicator"
    )
    
    indicator_map = {
        "Account Ownership": "ACC_OWNERSHIP",
        "Mobile Money Accounts": "ACC_MM_ACCOUNT"
    }
    
    selected_indicator = indicator_map[forecast_type]
    forecast_data = forecasts[forecasts['Indicator'] == selected_indicator].copy()
    
    # Scenario selector
    scenario = st.selectbox(
        "Select Scenario",
        ["Base (Event-Augmented)", "Optimistic", "Pessimistic", "Baseline (Trend Only)"],
        key="scenario_selector"
    )
    
    scenario_map = {
        "Base (Event-Augmented)": "Event_Augmented_Forecast",
        "Optimistic": "Optimistic_Forecast",
        "Pessimistic": "Pessimistic_Forecast",
        "Baseline (Trend Only)": "Baseline_Forecast"
    }
    
    selected_scenario = scenario_map[scenario]
    
    # Create forecast visualization
    fig_forecast = go.Figure()
    
    # Historical data
    if forecast_type == "Account Ownership":
        historical_years = [2014, 2017, 2021, 2024]
        historical_values = [22, 35, 46, 49]
        historical_name = "Account Ownership"
        color = "#2c3e50"
        target = 70
    else:
        historical_years = [2021, 2024]
        historical_values = [4.7, 9.45]
        historical_name = "Mobile Money Accounts"
        color = "#9b59b6"
        target = None
    
    fig_forecast.add_trace(go.Scatter(
        x=historical_years,
        y=historical_values,
        mode='lines+markers',
        name='Historical',
        line=dict(color=color, width=3),
        marker=dict(size=10)
    ))
    
    # Forecast
    forecast_years = forecast_data['Year'].values
    forecast_values = forecast_data[selected_scenario].values
    
    fig_forecast.add_trace(go.Scatter(
        x=forecast_years,
        y=forecast_values,
        mode='lines+markers',
        name=scenario,
        line=dict(color=color, width=3, dash='dash'),
        marker=dict(size=10, symbol='diamond')
    ))
    
    # Add target line for account ownership
    if target:
        fig_forecast.add_hline(y=target, line_dash="dot", line_color="red",
                             annotation_text=f"NFIS-II Target: {target}%")
    
    fig_forecast.update_layout(
        title=f"{forecast_type} Forecast ({scenario})",
        xaxis_title="Year",
        yaxis_title="Percentage (%)",
        hovermode='x unified',
        height=500
    )
    
    st.plotly_chart(fig_forecast, use_container_width=True)
    
    # Forecast table
    st.subheader("Forecast Values")
    
    display_df = forecast_data[['Year', selected_scenario]].copy()
    display_df.columns = ['Year', 'Forecast (%)']
    st.table(display_df)
    
    # Scenario comparison
    st.subheader("Scenario Comparison")
    
    fig_comparison = go.Figure()
    
    scenarios_to_plot = ['Baseline_Forecast', 'Event_Augmented_Forecast', 
                        'Optimistic_Forecast', 'Pessimistic_Forecast']
    scenario_colors = ['gray', 'blue', 'green', 'orange']
    scenario_names = ['Baseline', 'Event-Augmented', 'Optimistic', 'Pessimistic']
    
    for scenario_col, scenario_color, scenario_name in zip(scenarios_to_plot, scenario_colors, scenario_names):
        fig_comparison.add_trace(go.Scatter(
            x=forecast_years,
            y=forecast_data[scenario_col],
            mode='lines+markers',
            name=scenario_name,
            line=dict(color=scenario_color, width=2),
            marker=dict(size=8)
        ))
    
    fig_comparison.update_layout(
        title=f"{forecast_type} - Scenario Comparison",
        xaxis_title="Year",
        yaxis_title="Percentage (%)",
        hovermode='x unified',
        height=400
    )
    
    st.plotly_chart(fig_comparison, use_container_width=True)
    
    # Key milestones
    st.subheader("🎯 Key Projected Milestones")
    
    if forecast_type == "Account Ownership":
        st.markdown("""
        <div class="insight-box">
            <h4>2025 Milestones</h4>
            <ul>
                <li><strong>Base Scenario:</strong> 53.5% account ownership</li>
                <li><strong>NFIS-II Target:</strong> 70% (unlikely to be met)</li>
                <li><strong>Gap to Target:</strong> 16.5pp</li>
            </ul>
        </div>
        
        <div class="insight-box">
            <h4>2027 Milestones</h4>
            <ul>
                <li><strong>Base Scenario:</strong> 60.8% account ownership</li>
                <li><strong>Optimistic:</strong> 66.1% (if events exceed expectations)</li>
                <li><strong>Pessimistic:</strong> 55.6% (if events underperform)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="insight-box">
            <h4>2025 Milestones</h4>
            <ul>
                <li><strong>Base Scenario:</strong> 14.6% mobile money account ownership</li>
                <li><strong>Growth Rate:</strong> +5.2pp from 2024</li>
                <li><strong>Acceleration:</strong> Faster than 2021-2024 (+4.75pp)</li>
            </ul>
        </div>
        
        <div class="insight-box">
            <h4>2027 Milestones</h4>
            <ul>
                <li><strong>Base Scenario:</strong> 24.9% mobile money account ownership</li>
                <li><strong>Optimistic:</strong> 32.5% (rapid adoption scenario)</li>
                <li><strong>Pessimistic:</strong> 17.4% (slow adoption scenario)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

elif page == "Inclusion Projections":
    st.markdown('<h1 class="main-header">Inclusion Projections & Policy Insights</h1>', unsafe_allow_html=True)
    
    # Scenario selector for inclusion projections
    scenario = st.selectbox(
        "Select Forecast Scenario",
        ["Base (Event-Augmented)", "Optimistic", "Pessimistic"],
        key="inclusion_scenario"
    )
    
    scenario_map = {
        "Base (Event-Augmented)": "Event_Augmented_Forecast",
        "Optimistic": "Optimistic_Forecast",
        "Pessimistic": "Pessimistic_Forecast"
    }
    
    selected_scenario = scenario_map[scenario]
    
    # Progress toward target visualization
    st.subheader("Progress Toward NFIS-II 2025 Target (70% Account Ownership)")
    
    acc_forecast = forecasts[forecasts['Indicator'] == 'ACC_OWNERSHIP'].copy()
    acc_2025 = acc_forecast[acc_forecast['Year'] == 2025][selected_scenario].values[0]
    
    fig_progress = go.Figure(go.Indicator(
        mode = "number+gauge+delta",
        value = acc_2025,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Account Ownership 2025 Forecast"},
        delta = {'reference': 70, 'increasing': {'color': "green"}, 'decreasing': {'color': "red"}},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkgray"},
            'bar': {'color': "#2c3e50"},
            'steps': [
                {'range': [0, 50], 'color': "#e8f4f8"},
                {'range': [50, 70], 'color': "#d4e9f2"},
                {'range': [70, 100], 'color': "#c0dde8"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 70
            }
        }
    ))
    
    fig_progress.update_layout(height=400)
    st.plotly_chart(fig_progress, use_container_width=True)
    
    # Gap analysis
    gap_to_target = 70 - acc_2025
    
    st.markdown(f"""
    <div class="insight-box">
        <h4>Target Gap Analysis</h4>
        <p><strong>Current Forecast:</strong> {acc_2025:.1f}%</p>
        <p><strong>NFIS-II Target:</strong> 70%</p>
        <p><strong>Gap:</strong> {gap_to_target:.1f} percentage points</p>
        <p><strong>Assessment:</strong> The 70% target appears unlikely to be met without significant acceleration in implementation.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Combined inclusion projection
    st.subheader("Combined Inclusion Projection (2025-2027)")
    
    fig_combined = go.Figure()
    
    # Account ownership
    acc_forecast_scenario = acc_forecast[selected_scenario].values
    fig_combined.add_trace(go.Scatter(
        x=[2025, 2026, 2027],
        y=acc_forecast_scenario,
        mode='lines+markers',
        name='Account Ownership',
        line=dict(color='#2c3e50', width=3),
        marker=dict(size=10)
    ))
    
    # Mobile money accounts
    mm_forecast = forecasts[forecasts['Indicator'] == 'ACC_MM_ACCOUNT'].copy()
    mm_forecast_scenario = mm_forecast[selected_scenario].values
    fig_combined.add_trace(go.Scatter(
        x=[2025, 2026, 2027],
        y=mm_forecast_scenario,
        mode='lines+markers',
        name='Mobile Money Accounts',
        line=dict(color='#9b59b6', width=3),
        marker=dict(size=10)
    ))
    
    fig_combined.add_hline(y=70, line_dash="dash", line_color="red",
                         annotation_text="NFIS-II Target")
    
    fig_combined.update_layout(
        title=f"Financial Inclusion Projection ({scenario})",
        xaxis_title="Year",
        yaxis_title="Percentage (%)",
        hovermode='x unified',
        height=500
    )
    
    st.plotly_chart(fig_combined, use_container_width=True)
    
    # Answers to consortium's key questions
    st.subheader("📋 Answers to Consortium's Key Questions")
    
    st.markdown("""
    <div class="insight-box">
        <h4>Q1: What drives financial inclusion in Ethiopia?</h4>
        <p><strong>Key Drivers:</strong></p>
        <ul>
            <li><strong>Infrastructure:</strong> 4G coverage (37.5% → 70.8%) enabling digital access</li>
            <li><strong>Competition:</strong> Telebirr + M-Pesa driving innovation and adoption</li>
            <li><strong>Digital ID:</strong> Fayda enrollment (15M by 2025) reducing KYC friction</li>
            <li><strong>Interoperability:</strong> EthSwitch + EthioPay reducing transaction friction</li>
        </ul>
    </div>
    
    <div class="insight-box">
        <h4>Q2: How do events affect inclusion outcomes?</h4>
        <p><strong>Event Impacts:</strong></p>
        <ul>
            <li><strong>Telebirr Launch:</strong> +2.5pp on mobile money accounts (validated)</li>
            <li><strong>M-Pesa Launch:</strong> +2.4pp on mobile money accounts (validated)</li>
            <li><strong>Fayda ID:</strong> +0.9pp on account ownership (KYC reduction)</li>
            <li><strong>NFIS-II Strategy:</strong> +1.2pp on account ownership (policy coordination)</li>
        </ul>
        <p><strong>Lag Periods:</strong> Most impacts materialize over 6-18 months after events.</p>
    </div>
    
    <div class="insight-box">
        <h4>Q3: How did inclusion change in 2025, and how will it look in 2026-2027?</h4>
        <p><strong>2025 Forecast (Base Scenario):</strong></p>
        <ul>
            <li>Account Ownership: 53.5% (+4.5pp from 2024)</li>
            <li>Mobile Money Accounts: 14.6% (+5.2pp from 2024)</li>
        </ul>
        <p><strong>2026-2027 Projection:</strong></p>
        <ul>
            <li>Account Ownership: 57.2% → 60.8% (continued growth)</li>
            <li>Mobile Money Accounts: 19.8% → 24.9% (accelerating growth)</li>
        </ul>
        <p><strong>Trend:</strong> Mobile money adoption accelerating faster than account ownership.</p>
    </div>
    
    <div class="insight-box">
        <h4>Q4: What are the key uncertainties?</h4>
        <p><strong>Critical Uncertainties:</strong></p>
        <ul>
            <li><strong>Sparse Data:</strong> Only 5 Findex points over 13 years limit accuracy</li>
            <li><strong>Survey-Operator Disconnect:</strong> 65M registered vs 9.45% survey-reported MM ownership</li>
            <li><strong>Future Events:</strong> 2025 events (EthioPay, M-Pesa interop) are projections</li>
            <li><strong>Policy Implementation:</strong> NFIS-II effectiveness uncertain</li>
            <li><strong>Infrastructure:</strong> 4G rollout speed may drive faster adoption</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Data download section
st.sidebar.markdown("---")
st.sidebar.markdown("### Download Data")

@st.cache_data
def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')

# Download options
download_option = st.sidebar.selectbox(
    "Select data to download",
    ["Full Dataset", "Forecasts Only", "Event Catalog"]
)

if download_option == "Full Dataset":
    csv = convert_df_to_csv(df)
    st.sidebar.download_button(
        label="Download Full Dataset (CSV)",
        data=csv,
        file_name='ethiopia_fi_full_data.csv',
        mime='text/csv'
    )
elif download_option == "Forecasts Only":
    csv = convert_df_to_csv(forecasts)
    st.sidebar.download_button(
        label="Download Forecasts (CSV)",
        data=csv,
        file_name='ethiopia_fi_forecasts.csv',
        mime='text/csv'
    )
elif download_option == "Event Catalog":
    events = df[df['record_type'] == 'event'][['indicator', 'category', 'event_date', 'notes']]
    csv = convert_df_to_csv(events)
    st.sidebar.download_button(
        label="Download Event Catalog (CSV)",
        data=csv,
        file_name='ethiopia_fi_events.csv',
        mime='text/csv'
    )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p><strong>Ethiopia Financial Inclusion Forecast Dashboard</strong></p>
    <p>Built for Selam Analytics | Data: Global Findex, NBE, Operator Reports</p>
    <p><em>Forecasts based on limited historical data (5 Findex points over 13 years). 
    Use scenario analysis for planning.</em></p>
</div>
""", unsafe_allow_html=True)
