import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from datetime import datetime, timedelta

from src.analyze import (
    calculate_kpis,
    category_summary,
    daily_spending_summary,
    fetch_transactions,
    monthly_summary,
    payment_method_summary,
)
from src.config import SAMPLE_CSV_PATH
from src.data_generator import create_synthetic_expenses
from src.ingest import clean_expense_data, load_expense_csv, upsert_transactions
from src.models import init_db


st.set_page_config(
    page_title="💰 Personal Expense Tracker", 
    page_icon="💰", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============= PROFESSIONAL & MODERN CSS =============
CUSTOM_CSS = """
<style>
    * {
        margin: 0;
        padding: 0;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fb 0%, #c3cfe2 100%);
        color: #1f2937;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
        border-right: 2px solid #0066cc;
    }
    
    [data-testid="stSidebarNav"] {
        background: transparent;
    }
    
    .sidebar-title {
        color: #ffffff;
        font-size: 1.6rem;
        font-weight: 800;
        margin-bottom: 1rem;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    }
    
    .main-title {
        font-size: 2.8rem;
        font-weight: 900;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    
    .subtitle {
        color: #6b7280;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 500;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f3f4f6 100%);
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
        border-left: 4px solid #667eea;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.15);
        border-left: 4px solid #764ba2;
    }
    
    .metric-label {
        color: #6b7280;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        color: #1f2937;
        font-size: 1.75rem;
        font-weight: 900;
        letter-spacing: -0.5px;
    }
    
    .metric-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .section-title {
        font-size: 1.3rem;
        font-weight: 800;
        color: #1f2937;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
        display: inline-block;
    }
    
    .insight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        border-left: 4px solid #fbbf24;
    }
    
    .insight-title {
        font-size: 1rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        opacity: 0.95;
    }
    
    .insight-value {
        font-size: 1.4rem;
        font-weight: 600;
    }
    
    .positive {
        color: #10b981;
        font-weight: 700;
    }
    
    .negative {
        color: #ef4444;
        font-weight: 700;
    }
    
    .stTabs [data-baseweb="tab-list"] button {
        font-weight: 600;
        font-size: 1rem;
        color: #6b7280;
        border-bottom: 2px solid transparent;
    }
    
    .stTabs [aria-selected="true"] {
        color: #667eea !important;
        border-bottom: 2px solid #667eea !important;
    }
    
    .chart-container {
        background: white;
        border-radius: 12px;
        padding: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        border: 1px solid #e5e7eb;
    }
    
    .filter-section {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    }
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ============= HELPER FUNCTIONS =============
def metric_card(label: str, value: str, icon: str = "📊") -> None:
    """Enhanced metric card with icon and gradient"""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def create_insight_box(title: str, value: str, color_type: str = "neutral") -> None:
    """Create an insight box with colored text"""
    color_class = f'<span class="{color_type}">{value}</span>'
    st.markdown(
        f"""
        <div class="insight-box">
            <div class="insight-title">{title}</div>
            <div class="insight-value">{color_class}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def get_data() -> pd.DataFrame:
    init_db()
    return fetch_transactions()


# ============= SIDEBAR NAVIGATION =============
with st.sidebar:
    st.markdown('<div class="sidebar-title">💰 EXPENSE TRACKER</div>', unsafe_allow_html=True)
    st.caption("✨ Professional Financial Analytics Dashboard")
    st.divider()
    
    # Navigation Tabs
    page = st.radio(
        "📍 Navigate",
        ["🏠 Dashboard", "📊 Analysis", "💳 Transactions", "📈 Reports"],
        label_visibility="collapsed"
    )
    
    st.divider()
    
    # Data Management Section
    st.subheader("📥 Data Management", divider="blue")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎲 Sample Data", use_container_width=True):
            with st.spinner("🔄 Generating..."):
                create_synthetic_expenses(SAMPLE_CSV_PATH)
                raw = load_expense_csv(SAMPLE_CSV_PATH)
                cleaned = clean_expense_data(raw)
                upsert_transactions(cleaned, raw_source=str(SAMPLE_CSV_PATH))
                st.cache_data.clear()
                st.success("✅ Data ready!")
    
    with col2:
        if st.button("🔄 Refresh", use_container_width=True):
            st.cache_data.clear()
            st.rerun()
    
    # File Upload
    uploaded_file = st.file_uploader(
        "📤 Upload CSV",
        type=["csv"],
        help="Format: date, category, amount, payment_method, description, note"
    )
    
    if uploaded_file is not None:
        try:
            raw_upload = pd.read_csv(uploaded_file)
            cleaned_upload = clean_expense_data(raw_upload)
            inserted = upsert_transactions(cleaned_upload, raw_source="streamlit_upload")
            st.cache_data.clear()
            st.success(f"✅ {inserted} transactions imported!")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    st.divider()
    st.caption("💡 Need help? Check the CSV format in the hint above.")


# ============= MAIN CONTENT =============
df = get_data()

# Header
st.markdown('<div class="main-title">💰 Expense Analytics Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">📊 Real-time financial insights and spending analytics</div>',
    unsafe_allow_html=True,
)

# Check if data exists
if df.empty:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.info("👋 Welcome! Generate sample data or upload a CSV from the sidebar to begin.", icon="ℹ️")
    st.stop()

# ============= FILTER SECTION =============
with st.container():
    st.markdown('<div class="section-title">🔍 Advanced Filters</div>', unsafe_allow_html=True)
    
    months = sorted(df["month"].unique())
    categories = sorted(df["category"].dropna().unique())
    payment_methods = sorted(df["payment_method"].dropna().unique())
    
    filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)
    
    with filter_col1:
        selected_months = st.multiselect(
            "📅 Month",
            months,
            default=months[-3:] if len(months) > 0 else [],
            key="month_filter"
        )
    
    with filter_col2:
        selected_categories = st.multiselect(
            "🏷️ Categories",
            categories,
            default=categories,
            key="category_filter"
        )
    
    with filter_col3:
        selected_methods = st.multiselect(
            "💳 Payment Methods",
            payment_methods,
            default=payment_methods,
            key="method_filter"
        )
    
    with filter_col4:
        filter_amount = st.slider(
            "💵 Amount Range",
            float(df["amount"].min()),
            float(df["amount"].max()),
            (float(df["amount"].min()), float(df["amount"].max())),
            key="amount_filter"
        )

# Apply Filters
if selected_months:
    filtered = df[
        df["month"].isin(selected_months)
        & df["category"].isin(selected_categories)
        & df["payment_method"].isin(selected_methods)
        & (df["amount"] >= filter_amount[0])
        & (df["amount"] <= filter_amount[1])
    ]
else:
    filtered = df.copy()

# Calculate KPIs
kpis = calculate_kpis(filtered)

# ============= KPI SECTION =============
st.markdown('<div class="section-title">📊 Key Performance Indicators</div>', unsafe_allow_html=True)

kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5 = st.columns(5, gap="small")

with kpi_col1:
    metric_card(
        "💰 Income",
        f"Rs. {kpis['total_income']:,.0f}",
        "📈"
    )

with kpi_col2:
    metric_card(
        "💸 Spending",
        f"Rs. {kpis['total_spent']:,.0f}",
        "📉"
    )

with kpi_col3:
    metric_card(
        "🏦 Savings",
        f"Rs. {kpis['net_savings']:,.0f}",
        "💎"
    )

with kpi_col4:
    metric_card(
        "📅 Daily Avg",
        f"Rs. {kpis['average_daily_spend']:,.0f}",
        "📊"
    )

with kpi_col5:
    metric_card(
        "🔝 Top Category",
        str(kpis["highest_spending_category"]),
        "🎯"
    )

# ============= TABS CONTENT =============
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "📈 Trends",
    "💡 Insights",
    "💳 Transactions"
])

# ============= TAB 1: OVERVIEW =============
with tab1:
    overview_col1, overview_col2 = st.columns([1.2, 1])
    
    with overview_col1:
        st.markdown('<div class="section-title">📊 Category-wise Spending</div>', unsafe_allow_html=True)
        cat_data = category_summary(filtered)
        if not cat_data.empty:
            fig = px.bar(
                cat_data,
                x="total_spent",
                y="category",
                orientation="h",
                color="total_spent",
                color_continuous_scale="Viridis",
                labels={"total_spent": "Amount (Rs.)", "category": "Category"},
                text="total_spent"
            )
            fig.update_traces(texttemplate="Rs. %{x:,.0f}", textposition="auto", textfont=dict(size=11))
            fig.update_layout(
                height=450,
                margin=dict(l=10, r=10, t=20, b=10),
                coloraxis_showscale=False,
                hovermode="y unified",
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available")
    
    with overview_col2:
        st.markdown('<div class="section-title">💳 Payment Method Distribution</div>', unsafe_allow_html=True)
        method_data = payment_method_summary(filtered)
        if not method_data.empty:
            fig = px.pie(
                method_data,
                names="payment_method",
                values="total_spent",
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig.update_traces(textinfo="label+percent", textposition="auto", textfont=dict(size=11))
            fig.update_layout(
                height=450,
                margin=dict(l=10, r=10, t=20, b=10),
                hovermode="closest"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available")

# ============= TAB 2: TRENDS =============
with tab2:
    st.markdown('<div class="section-title">📈 Monthly Spending & Savings Trend</div>', unsafe_allow_html=True)
    month_data = monthly_summary(filtered)
    
    if not month_data.empty:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=month_data["month"],
            y=month_data["total_spent"],
            mode='lines+markers',
            name='Spending',
            fill='tozeroy',
            line=dict(color='#ef4444', width=3),
            marker=dict(size=10, symbol='circle')
        ))
        fig.add_trace(go.Scatter(
            x=month_data["month"],
            y=month_data["savings"],
            mode='lines+markers',
            name='Savings',
            fill='tozeroy',
            line=dict(color='#10b981', width=3),
            marker=dict(size=10, symbol='diamond')
        ))
        fig.update_layout(
            height=400,
            margin=dict(l=10, r=10, t=20, b=10),
            hovermode="x unified",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(size=12)
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data available")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="section-title">📅 Daily Spending Trend</div>', unsafe_allow_html=True)
        daily_data = daily_spending_summary(filtered)
        if not daily_data.empty:
            fig = px.area(
                daily_data,
                x="day",
                y="daily_spent",
                labels={"daily_spent": "Daily Spend (Rs.)", "day": "Date"},
                color_discrete_sequence=["#667eea"]
            )
            fig.update_layout(
                height=350,
                margin=dict(l=10, r=10, t=20, b=10),
                hovermode="x unified",
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available")
    
    with col2:
        st.markdown('<div class="section-title">📊 Spending Distribution</div>', unsafe_allow_html=True)
        if not filtered.empty and len(filtered[filtered["amount"] < 0]) > 0:
            spending_data = filtered[filtered["amount"] < 0].copy()
            spending_data["range"] = pd.cut(
                spending_data["amount"].abs(),
                bins=5,
                labels=["Very Low", "Low", "Medium", "High", "Very High"]
            )
            range_counts = spending_data["range"].value_counts().sort_index()
            
            fig = px.bar(
                x=range_counts.index,
                y=range_counts.values,
                labels={"x": "Spending Range", "y": "Frequency"},
                color=range_counts.values,
                color_continuous_scale="Reds"
            )
            fig.update_layout(
                height=350,
                margin=dict(l=10, r=10, t=20, b=10),
                showlegend=False,
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available")

# ============= TAB 3: INSIGHTS =============
with tab3:
    insight_col1, insight_col2 = st.columns(2)
    
    with insight_col1:
        st.markdown('<div class="section-title">💡 Financial Insights</div>', unsafe_allow_html=True)
        
        total_spent = kpis['total_spent']
        total_income = kpis['total_income']
        savings_rate = (kpis['net_savings'] / total_income * 100) if total_income > 0 else 0
        
        col_insight1, col_insight2 = st.columns(2)
        with col_insight1:
            create_insight_box(
                "💎 Savings Rate",
                f"{savings_rate:.1f}%",
                "positive" if savings_rate > 0 else "negative"
            )
        
        with col_insight2:
            spending_ratio = (total_spent / total_income * 100) if total_income > 0 else 0
            create_insight_box(
                "📊 Spending Ratio",
                f"{spending_ratio:.1f}%",
                "negative" if spending_ratio > 80 else "positive"
            )
        
        # Category insights
        cat_data = category_summary(filtered)
        if not cat_data.empty:
            st.markdown('<div class="section-title">🎯 Top Spending Category</div>', unsafe_allow_html=True)
            top_cat = cat_data.iloc[0]
            st.metric(
                f"🏷️ {top_cat['category']}",
                f"Rs. {top_cat['total_spent']:,.0f}"
            )
    
    with insight_col2:
        st.markdown('<div class="section-title">📋 Summary Report</div>', unsafe_allow_html=True)
        
        summary_text = f"""
        **📊 Period Summary**
        - **Duration:** {selected_months[0] if selected_months else 'All'} → {selected_months[-1] if selected_months else 'All'}
        - **Total Transactions:** {len(filtered):,}
        - **Income Categories:** {filtered[filtered['amount'] > 0]['category'].nunique()}
        - **Expense Categories:** {filtered[filtered['amount'] < 0]['category'].nunique()}
        - **Payment Methods:** {len(selected_methods)}
        
        **💰 Financial Summary**
        - **Average Transaction:** Rs. {filtered['amount'].mean():.2f}
        - **Largest Expense:** Rs. {abs(filtered[filtered['amount'] < 0]['amount']).max():,.2f}
        - **Largest Income:** Rs. {filtered[filtered['amount'] > 0]['amount'].max():,.2f}
        """
        
        st.markdown(summary_text)
        
        # Budget Status
        st.markdown('<div class="section-title">🎯 Budget Status</div>', unsafe_allow_html=True)
        
        if total_spent > 0:
            if savings_rate < 10:
                st.warning(
                    f"⚠️ Low savings rate detected ({savings_rate:.1f}%). Consider reviewing high-spending categories.",
                    icon="⚠️"
                )
            elif savings_rate > 30:
                st.success(
                    f"✅ Excellent savings rate ({savings_rate:.1f}%)! You're doing great! 🎉",
                    icon="✅"
                )
            else:
                st.info(
                    f"💡 Good balance with {savings_rate:.1f}% savings rate. Keep it up! 📈",
                    icon="💡"
                )

# ============= TAB 4: TRANSACTIONS =============
with tab4:
    st.markdown('<div class="section-title">📋 Transaction Details</div>', unsafe_allow_html=True)
    
    # Search and Sort Controls
    search_col1, search_col2, search_col3 = st.columns([2, 1, 1])
    
    with search_col1:
        search_term = st.text_input(
            "🔍 Search",
            placeholder="Search by description or note...",
            key="search"
        )
    
    with search_col2:
        sort_by = st.selectbox(
            "Sort by",
            ["Latest First", "Oldest First", "Highest Amount", "Lowest Amount"],
            key="sort"
        )
    
    with search_col3:
        transaction_type = st.selectbox(
            "Type",
            ["All", "Income", "Expense"],
            key="type_filter"
        )
    
    # Apply search and filters
    search_filtered = filtered.copy()
    
    if search_term:
        search_filtered = search_filtered[
            search_filtered["description"].str.contains(search_term, case=False, na=False) |
            search_filtered["note"].str.contains(search_term, case=False, na=False)
        ]
    
    if transaction_type == "Income":
        search_filtered = search_filtered[search_filtered["amount"] > 0]
    elif transaction_type == "Expense":
        search_filtered = search_filtered[search_filtered["amount"] < 0]
    
    # Apply sort
    if sort_by == "Latest First":
        search_filtered = search_filtered.sort_values("date", ascending=False)
    elif sort_by == "Oldest First":
        search_filtered = search_filtered.sort_values("date", ascending=True)
    elif sort_by == "Highest Amount":
        search_filtered = search_filtered.sort_values("amount", ascending=False)
    else:
        search_filtered = search_filtered.sort_values("amount", ascending=True)
    
    # Display transactions
    display_cols = ["date", "category", "amount", "payment_method", "description", "note"]
    st.dataframe(
        search_filtered[display_cols],
        use_container_width=True,
        hide_index=True,
        height=500
    )
    
    # Export options
    st.markdown('<div class="section-title">📥 Export Data</div>', unsafe_allow_html=True)
    
    export_col1, export_col2, export_col3, export_col4 = st.columns(4)
    
    with export_col1:
        csv = search_filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            "📥 CSV",
            csv,
            "expenses.csv",
            "text/csv",
            use_container_width=True
        )
    
    with export_col2:
        json_data = search_filtered.to_json(orient="records", date_format="iso").encode("utf-8")
        st.download_button(
            "📥 JSON",
            json_data,
            "expenses.json",
            "application/json",
            use_container_width=True
        )
    
    with export_col3:
        st.metric("Total Transactions", len(search_filtered))
    
    with export_col4:
        st.metric("Total Amount", f"Rs. {search_filtered['amount'].sum():,.0f}")

# ============= FOOTER =============
st.divider()
st.markdown(
    """
    <div style="text-align: center; color: #6b7280; font-size: 0.85rem; margin-top: 2rem;">
        <p>💰 <strong>Personal Expense Tracker</strong> | Professional Analytics Dashboard</p>
        <p style="font-size: 0.8rem; margin-top: 0.5rem;">Built with Python, SQLite, Pandas & Streamlit | v2.0 🚀</p>
    </div>
    """,
    unsafe_allow_html=True
)
