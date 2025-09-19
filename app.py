import streamlit as st
import pandas as pd
import numpy as np
import json
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# Set page config
st.set_page_config(
    page_title="TLS Cost Input & Ranking System",
    page_icon="🚛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e40af 0%, #7c3aed 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: #f8fafc;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #3b82f6;
    }
    .calculation-box {
        background: #fef3c7;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #f59e0b;
        margin: 0.5rem 0;
    }
    .efficiency-high { color: #059669; font-weight: bold; }
    .efficiency-medium { color: #d97706; font-weight: bold; }
    .efficiency-low { color: #dc2626; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'locations_data' not in st.session_state:
    st.session_state.locations_data = {
        'DIRECT MILLSITE': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'CROSSING VITO': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'BATO': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'ESCALANTE': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'SAN JOSE': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'PALAU': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'BAGAWINES': {'region': 'NORTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'CANIBUNGAN': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'MANAPLA': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'SAN ISIDRO': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'SARAVIA': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'MURCIA': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'MA-AO': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0},
        'LA CASTELLANA': {'region': 'SOUTH', 'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 'ta_inc': 0.0, 'lkgtc': 0.0}
    }

def calculate_metrics(location_data):
    """Calculate derived metrics for a location"""
    # Fuel Cost = (Fuel Cons × Diesel Price) ÷ 32
    fuel_cost = (location_data['fuel_cons'] * location_data['diesel_price']) / 32
    
    # Total Cost = TLS Opn + Drivers/Hauler + Fuel Cost + T.A.& Inc
    total_cost = location_data['tls_opn'] + location_data['drivers_hauler'] + fuel_cost + location_data['ta_inc']
    
    # Cost per LKG = Total Cost ÷ LKGTC
    cost_per_lkg = total_cost / location_data['lkgtc'] if location_data['lkgtc'] > 0 else 0
    
    # LKG per PHP = LKGTC ÷ Cost per LKG
    lkg_per_php = location_data['lkgtc'] / cost_per_lkg if cost_per_lkg > 0 else 0
    
    return {
        'fuel_cost': fuel_cost,
        'total_cost': total_cost,
        'cost_per_lkg': cost_per_lkg,
        'lkg_per_php': lkg_per_php
    }

def get_efficiency_class(score):
    """Get efficiency classification"""
    if score >= 4000:
        return "efficiency-high", "🥇 Excellent"
    elif score >= 2000:
        return "efficiency-medium", "🥈 Good"
    elif score >= 1000:
        return "efficiency-medium", "🥉 Average"
    else:
        return "efficiency-low", "❌ Poor"

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🚛 TLS Cost Input & Ranking System</h1>
        <p>Input transportation costs and calculate efficiency rankings | Crop Year 2024-2025</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("🎛️ Controls")
    
    # Navigation
    page = st.sidebar.selectbox(
        "Select Page",
        ["📝 Cost Input", "🏆 Efficiency Ranking", "📊 Cost Analysis", "🧮 Calculation Tester"]
    )
    
    if page == "📝 Cost Input":
        cost_input_page()
    elif page == "🏆 Efficiency Ranking":
        ranking_page()
    elif page == "📊 Cost Analysis":
        analysis_page()
    elif page == "🧮 Calculation Tester":
        calculation_tester_page()

def cost_input_page():
    st.header("📝 Cost Input")
    st.write("Enter the cost breakdown for each unloading point. LKGTC values are required for efficiency calculation.")
    
    # Add new location
    with st.expander("➕ Add New Location"):
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            new_location_name = st.text_input("Location Name").upper()
        with col2:
            new_region = st.selectbox("Region", ["NORTH", "SOUTH"])
        with col3:
            if st.button("Add Location"):
                if new_location_name and new_location_name not in st.session_state.locations_data:
                    st.session_state.locations_data[new_location_name] = {
                        'region': new_region,
                        'barangay_fee': 0.0, 'rental_rate': 0.0, 'tls_opn': 0.0, 
                        'drivers_hauler': 0.0, 'fuel_cons': 0.0, 'diesel_price': 0.0, 
                        'ta_inc': 0.0, 'lkgtc': 0.0
                    }
                    st.success(f"Added {new_location_name}")
                    st.rerun()
    
    # Display locations
    for location_name, data in st.session_state.locations_data.items():
        with st.expander(f"🏭 {location_name} ({data['region']})", expanded=False):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                data['barangay_fee'] = st.number_input(f"Barangay Fee", value=data['barangay_fee'], step=0.01, key=f"bf_{location_name}")
                data['rental_rate'] = st.number_input(f"Rental Rate", value=data['rental_rate'], step=0.01, key=f"rr_{location_name}")
                data['tls_opn'] = st.number_input(f"TLS Opn", value=data['tls_opn'], step=0.01, key=f"tls_{location_name}")
            
            with col2:
                data['drivers_hauler'] = st.number_input(f"Drivers/Hauler", value=data['drivers_hauler'], step=0.01, key=f"dh_{location_name}")
                data['fuel_cons'] = st.number_input(f"Fuel Cons", value=data['fuel_cons'], step=0.01, key=f"fc_{location_name}")
                data['diesel_price'] = st.number_input(f"Diesel Price", value=data['diesel_price'], step=0.01, key=f"dp_{location_name}")
            
            with col3:
                data['ta_inc'] = st.number_input(f"T.A.& Inc", value=data['ta_inc'], step=0.01, key=f"ta_{location_name}")
                data['lkgtc'] = st.number_input(f"LKGTC (Today)", value=data['lkgtc'], step=0.01, key=f"lkg_{location_name}")
            
            with col4:
                if data['lkgtc'] > 0:
                    metrics = calculate_metrics(data)
                    st.markdown("**📊 Calculated Values:**")
                    st.markdown(f"**Fuel Cost:** ₱{metrics['fuel_cost']:.2f}")
                    st.markdown(f"**Total Cost:** ₱{metrics['total_cost']:.2f}")
                    st.markdown(f"**Cost per LKG:** ₱{metrics['cost_per_lkg']:.4f}")
                    st.markdown(f"**LKG per PHP:** {metrics['lkg_per_php']:.2f}")
                    
                    efficiency_class, efficiency_label = get_efficiency_class(metrics['lkg_per_php'])
                    st.markdown(f"<span class='{efficiency_class}'>{efficiency_label}</span>", unsafe_allow_html=True)
            
            # Delete button
            if st.button(f"🗑️ Delete {location_name}", key=f"del_{location_name}"):
                del st.session_state.locations_data[location_name]
                st.rerun()

def ranking_page():
    st.header("🏆 Efficiency Rankings")
    st.write("Locations are ranked by efficiency score (LKGTC ÷ Cost per LKG). Higher scores indicate better efficiency.")
    
    # Calculate rankings
    rankings = []
    for location_name, data in st.session_state.locations_data.items():
        if data['lkgtc'] > 0:
            metrics = calculate_metrics(data)
            rankings.append({
                'Location': location_name,
                'Region': data['region'],
                'LKGTC': data['lkgtc'],
                'Total Cost': metrics['total_cost'],
                'Cost per LKG': metrics['cost_per_lkg'],
                'LKG per PHP': metrics['lkg_per_php'],
                'T.A.& Inc': data['ta_inc']
            })
    
    if not rankings:
        st.warning("No data available. Please add locations and enter LKGTC values.")
        return
    
    # Sort by efficiency score
    rankings_df = pd.DataFrame(rankings).sort_values('LKG per PHP', ascending=False).reset_index(drop=True)
    rankings_df.index += 1  # Start ranking from 1
    
    # Display rankings table
    st.subheader("📋 Rankings Table")
    
    # Format the dataframe for display
    display_df = rankings_df.copy()
    display_df['Rank'] = display_df.index
    display_df['LKGTC'] = display_df['LKGTC'].apply(lambda x: f"{x:,.0f}")
    display_df['Total Cost'] = display_df['Total Cost'].apply(lambda x: f"₱{x:.2f}")
    display_df['Cost per LKG'] = display_df['Cost per LKG'].apply(lambda x: f"₱{x:.4f}")
    display_df['LKG per PHP'] = display_df['LKG per PHP'].apply(lambda x: f"{x:.2f}")
    display_df['T.A.& Inc'] = display_df['T.A.& Inc'].apply(lambda x: f"₱{x:.2f}")
    
    # Reorder columns
    display_df = display_df[['Rank', 'Location', 'Region', 'LKGTC', 'Total Cost', 'Cost per LKG', 'LKG per PHP', 'T.A.& Inc']]
    
    st.dataframe(display_df, use_container_width=True)
    
    # Statistics cards
    st.subheader("📊 Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Total Locations</h3>
            <h2 style="color: #3b82f6;">{len(rankings)}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        avg_efficiency = rankings_df['LKG per PHP'].mean()
        st.markdown(f"""
        <div class="metric-card">
            <h3>Avg LKG per PHP</h3>
            <h2 style="color: #059669;">{avg_efficiency:.2f}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        best_location = rankings_df.iloc[0]['Location']
        best_score = rankings_df.iloc[0]['LKG per PHP']
        st.markdown(f"""
        <div class="metric-card">
            <h3>Most Efficient</h3>
            <h2 style="color: #7c3aed;">{best_location}</h2>
            <p>Score: {best_score:.2f}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        total_capacity = rankings_df['LKGTC'].sum()
        st.markdown(f"""
        <div class="metric-card">
            <h3>Total LKGTC</h3>
            <h2 style="color: #d97706;">{total_capacity:,.0f}</h2>
        </div>
        """, unsafe_allow_html=True)

def analysis_page():
    st.header("📊 Cost Analysis")
    st.write("Detailed breakdown of cost components and trends across all locations.")
    
    # Prepare data
    analysis_data = []
    for location_name, data in st.session_state.locations_data.items():
        if data['lkgtc'] > 0:
            metrics = calculate_metrics(data)
            analysis_data.append({
                'Location': location_name,
                'Region': data['region'],
                'LKGTC': data['lkgtc'],
                'TLS Opn': data['tls_opn'],
                'Drivers/Hauler': data['drivers_hauler'],
                'Fuel Cost': metrics['fuel_cost'],
                'T.A.& Inc': data['ta_inc'],
                'Total Cost': metrics['total_cost'],
                'Cost per LKG': metrics['cost_per_lkg'],
                'LKG per PHP': metrics['lkg_per_php']
            })
    
    if not analysis_data:
        st.warning("No data available for analysis.")
        return
    
    df = pd.DataFrame(analysis_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌍 Regional Comparison")
        regional_stats = df.groupby('Region').agg({
            'LKGTC': ['count', 'sum'],
            'LKG per PHP': 'mean',
            'Total Cost': 'mean'
        }).round(2)
        
        regional_stats.columns = ['Locations', 'Total LKGTC', 'Avg Efficiency', 'Avg Total Cost']
        st.dataframe(regional_stats)
        
        # Regional efficiency chart
        fig_regional = px.bar(
            df.groupby('Region')['LKG per PHP'].mean().reset_index(),
            x='Region', y='LKG per PHP',
            title='Average LKG per PHP by Region',
            color='Region'
        )
        st.plotly_chart(fig_regional, use_container_width=True)
    
    with col2:
        st.subheader("🏆 Top Performers")
        top_performers = df.nlargest(5, 'LKG per PHP')[['Location', 'LKG per PHP', 'Total Cost', 'Cost per LKG']]
        
        for idx, row in top_performers.iterrows():
            st.markdown(f"""
            <div class="metric-card">
                <h4>#{top_performers.index.get_loc(idx) + 1} {row['Location']}</h4>
                <p><strong>Efficiency:</strong> {row['LKG per PHP']:.2f}</p>
                <p><strong>Total Cost:</strong> ₱{row['Total Cost']:.2f}</p>
                <p><strong>Cost per LKG:</strong> ₱{row['Cost per LKG']:.4f}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Cost breakdown chart
    st.subheader("💰 Cost Breakdown Analysis")
    cost_components = ['TLS Opn', 'Drivers/Hauler', 'Fuel Cost', 'T.A.& Inc']
    
    fig_breakdown = go.Figure()
    
    for component in cost_components:
        fig_breakdown.add_trace(go.Bar(
            name=component,
            x=df['Location'],
            y=df[component],
        ))
    
    fig_breakdown.update_layout(
        title='Cost Breakdown by Location',
        xaxis_title='Location',
        yaxis_title='Cost (₱)',
        barmode='stack',
        xaxis_tickangle=-45
    )
    
    st.plotly_chart(fig_breakdown, use_container_width=True)
    
    # Efficiency vs Cost scatter plot
    st.subheader("⚡ Efficiency vs Total Cost")
    fig_scatter = px.scatter(
        df, x='Total Cost', y='LKG per PHP',
        color='Region', size='LKGTC',
        hover_data=['Location'],
        title='LKG per PHP vs Total Cost (Size = LKGTC)'
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

def calculation_tester_page():
    st.header("🧮 Calculation Verification Tool")
    st.write("Test the calculation formulas with custom values.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Input Values")
        tls_opn = st.number_input("TLS Opn", value=50.0, step=0.01)
        drivers_hauler = st.number_input("Drivers/Hauler", value=100.0, step=0.01)
        fuel_cons = st.number_input("Fuel Cons", value=32.0, step=0.01)
        diesel_price = st.number_input("Diesel Price", value=60.0, step=0.01)
        ta_inc = st.number_input("T.A.& Inc", value=200.0, step=0.01)
        lkgtc = st.number_input("LKGTC", value=1000.0, step=0.01)
    
    with col2:
        st.subheader("📊 Calculation Results")
        
        # Calculate step by step
        fuel_cost = (fuel_cons * diesel_price) / 32
        total_cost = tls_opn + drivers_hauler + fuel_cost + ta_inc
        cost_per_lkg = total_cost / lkgtc if lkgtc > 0 else 0
        lkg_per_php = lkgtc / cost_per_lkg if cost_per_lkg > 0 else 0
        
        st.markdown(f"""
        <div class="calculation-box">
            <h4>🔥 Fuel Cost Calculation:</h4>
            <p>({fuel_cons} × {diesel_price}) ÷ 32 = <strong>₱{fuel_cost:.4f}</strong></p>
        </div>
        
        <div class="calculation-box">
            <h4>💰 Total Cost Calculation:</h4>
            <p>{tls_opn} + {drivers_hauler} + {fuel_cost:.4f} + {ta_inc} = <strong>₱{total_cost:.4f}</strong></p>
        </div>
        
        <div class="calculation-box">
            <h4>⚖️ Cost per LKG Calculation:</h4>
            <p>{total_cost:.4f} ÷ {lkgtc} = <strong>₱{cost_per_lkg:.6f}</strong></p>
        </div>
        
        <div class="calculation-box">
            <h4>⚡ LKG per PHP Calculation:</h4>
            <p>{lkgtc} ÷ {cost_per_lkg:.6f} = <strong>{lkg_per_php:.6f}</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Manual verification
        st.subheader("✅ Manual Verification")
        expected_fuel_cost = (fuel_cons * diesel_price) / 32
        expected_total_cost = tls_opn + drivers_hauler + expected_fuel_cost + ta_inc
        expected_cost_per_lkg = expected_total_cost / lkgtc if lkgtc > 0 else 0
        
        st.write(f"Expected Fuel Cost: {expected_fuel_cost:.4f}")
        st.write(f"Expected Total Cost: {expected_total_cost:.4f}")
        st.write(f"Expected Cost per LKG: {expected_cost_per_lkg:.6f}")
        
        # Efficiency classification
        efficiency_class, efficiency_label = get_efficiency_class(lkg_per_php)
        st.markdown(f"<h3 class='{efficiency_class}'>Classification: {efficiency_label}</h3>", unsafe_allow_html=True)

    # Sidebar actions
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔧 Actions")
    
    if st.sidebar.button("🔄 Recalculate All"):
        st.success("All calculations updated!")
        st.rerun()
    
    if st.sidebar.button("🗑️ Clear All Data"):
        if st.sidebar.checkbox("Confirm deletion"):
            st.session_state.locations_data = {}
            st.success("All data cleared!")
            st.rerun()
    
    if st.sidebar.button("📥 Download CSV"):
        # Prepare data for download
        download_data = []
        for location_name, data in st.session_state.locations_data.items():
            if data['lkgtc'] > 0:
                metrics = calculate_metrics(data)
                download_data.append({
                    'Location': location_name,
                    'Region': data['region'],
                    'Barangay Fee': data['barangay_fee'],
                    'Rental Rate': data['rental_rate'],
                    'TLS Opn': data['tls_opn'],
                    'Drivers/Hauler': data['drivers_hauler'],
                    'Fuel Cons': data['fuel_cons'],
                    'Diesel Price': data['diesel_price'],
                    'Fuel Cost': metrics['fuel_cost'],
                    'T.A.& Inc': data['ta_inc'],
                    'LKGTC': data['lkgtc'],
                    'Total Cost': metrics['total_cost'],
                    'Cost per LKG': metrics['cost_per_lkg'],
                    'LKG per PHP': metrics['lkg_per_php']
                })
        
        if download_data:
            df_download = pd.DataFrame(download_data)
            csv = df_download.to_csv(index=False)
            st.sidebar.download_button(
                label="📄 Download CSV",
                data=csv,
                file_name=f"TLS_Cost_Rankings_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

if __name__ == "__main__":
    main()
