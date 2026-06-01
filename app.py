import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from io import BytesIO
from datetime import datetime
import re

# Set page configuration
st.set_page_config(
    page_title="Data Cleaning & Reporting Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme
st.markdown("""
    <style>
    [data-testid="stMetricLabel"] {
        display: flex;
        align-items: center;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .kpi-value {
        font-size: 32px;
        font-weight: bold;
    }
    .kpi-label {
        font-size: 14px;
        opacity: 0.9;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #1f1f1f;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #667eea;
    }
    </style>
    """, unsafe_allow_html=True)

# ==================== DATA CLEANING FUNCTIONS ====================

def remove_duplicates(df):
    """Remove duplicate rows"""
    initial_rows = len(df)
    df = df.drop_duplicates()
    removed = initial_rows - len(df)
    return df, removed

def handle_missing_values(df):
    """Handle missing values intelligently"""
    missing_data = {}
    
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if df[col].dtype in ['float64', 'int64']:
                df[col].fillna(df[col].median(), inplace=True)
            else:
                df[col].fillna('Unknown', inplace=True)
            missing_data[col] = df[col].isnull().sum()
    
    return df, missing_data

def standardize_text(df):
    """Standardize text formatting"""
    for col in df.select_dtypes(include=['object']).columns:
        if col not in ['Email']:
            df[col] = df[col].str.strip().str.title()
    return df

def clean_emails(df):
    """Clean and validate email addresses"""
    if 'Email' in df.columns:
        # Remove extra spaces and convert to lowercase
        df['Email'] = df['Email'].str.strip().str.lower()
        # Mark invalid emails as 'Invalid'
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        df.loc[~df['Email'].str.match(email_pattern, na=False), 'Email'] = 'Invalid'
    return df

def fix_date_format(df):
    """Fix and standardize date formats"""
    if 'Date' in df.columns:
        for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%d-%m-%Y', '%m-%d-%Y']:
            try:
                df['Date'] = pd.to_datetime(df['Date'], format=fmt, errors='coerce')
                break
            except:
                pass
        if df['Date'].dtype == 'object':
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df['Date'] = df['Date'].fillna(pd.Timestamp.today())
    return df

def clean_numeric_columns(df):
    """Clean and validate numeric columns"""
    numeric_cols = ['Sales', 'Revenue']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            # Fill missing numeric values with the column median to preserve variance
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            df[col] = df[col].clip(lower=0)
    return df

def detect_outliers(df, columns=['Sales', 'Revenue']):
    """Detect outliers using IQR method"""
    outliers_info = {}
    for col in columns:
        if col in df.columns:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outlier_count = len(df[(df[col] < lower_bound) | (df[col] > upper_bound)])
            outliers_info[col] = {
                'count': outlier_count,
                'percentage': (outlier_count / len(df)) * 100
            }
    return outliers_info

def validate_regions(df):
    """Validate and standardize region values"""
    if 'Region' in df.columns:
        valid_regions = ['North', 'South', 'East', 'West', 'Central']
        df['Region'] = df['Region'].apply(
            lambda x: x if x in valid_regions else 'Unknown'
        )
    return df

def calculate_data_quality_score(df, initial_missing, duplicates_removed):
    """Calculate overall data quality score"""
    total_cells = df.shape[0] * df.shape[1]
    null_cells = df.isnull().sum().sum()
    duplicate_percentage = (duplicates_removed / (duplicates_removed + df.shape[0])) * 100 if duplicates_removed > 0 else 0
    
    quality_score = 100 - ((null_cells / total_cells) * 50 + duplicate_percentage * 0.5)
    quality_score = max(0, min(100, quality_score))
    
    return quality_score

def clean_dataset(df):
    """Complete cleaning pipeline"""
    initial_shape = df.shape
    initial_missing = df.isnull().sum().sum()
    
    # Apply cleaning steps
    df, duplicates_removed = remove_duplicates(df)
    df, missing_data = handle_missing_values(df)
    df = clean_emails(df)
    df = fix_date_format(df)
    df = clean_numeric_columns(df)
    df = standardize_text(df)
    df = validate_regions(df)
    
    # Calculate metrics
    outliers_info = detect_outliers(df)
    quality_score = calculate_data_quality_score(df, initial_missing, duplicates_removed)
    
    cleaning_summary = {
        'initial_rows': initial_shape[0],
        'initial_cols': initial_shape[1],
        'final_rows': df.shape[0],
        'final_cols': df.shape[1],
        'duplicates_removed': duplicates_removed,
        'initial_missing': initial_missing,
        'missing_data_by_column': missing_data,
        'outliers_info': outliers_info,
        'quality_score': quality_score
    }
    
    return df, cleaning_summary

# ==================== SESSION STATE ====================

if 'original_df' not in st.session_state:
    st.session_state.original_df = None
if 'cleaned_df' not in st.session_state:
    st.session_state.cleaned_df = None
if 'cleaning_summary' not in st.session_state:
    st.session_state.cleaning_summary = None
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False

# ==================== MAIN APP ====================

def main():
    # Header
    st.title("📊 Data Cleaning & Reporting Automation Dashboard")
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration Panel")
        
        data_source = st.radio(
            "Select Data Source:",
            ("📤 Upload File", "🎲 Generate Sample Data"),
            help="Choose whether to upload your own data or use sample data"
        )
        
        st.markdown("---")
        
        if data_source == "📤 Upload File":
            uploaded_file = st.file_uploader(
                "Upload CSV or Excel file",
                type=['csv', 'xlsx', 'xls'],
                help="Accepted formats: CSV, XLSX, XLS"
            )
            
            if uploaded_file is not None:
                try:
                    if uploaded_file.name.endswith('.csv'):
                        st.session_state.original_df = pd.read_csv(uploaded_file)
                    else:
                        st.session_state.original_df = pd.read_excel(uploaded_file)
                    st.session_state.data_loaded = True
                    st.success("✅ File uploaded successfully!")
                except Exception as e:
                    st.error(f"❌ Error loading file: {e}")
        
        else:  # Generate Sample Data
            if st.button("🎲 Generate Sample Dataset", use_container_width=True):
                st.session_state.original_df = generate_sample_dirty_data()
                st.session_state.data_loaded = True
                st.success("✅ Sample dataset generated!")
        
        st.markdown("---")
        
        if st.session_state.data_loaded and st.session_state.original_df is not None:
            if st.button("🧹 Start Data Cleaning", use_container_width=True, type="primary"):
                with st.spinner("Cleaning data..."):
                    cleaned_df, summary = clean_dataset(st.session_state.original_df.copy())
                    st.session_state.cleaned_df = cleaned_df
                    st.session_state.cleaning_summary = summary
                st.success("✅ Data cleaning completed!")
            
            st.markdown("---")
            st.subheader("📥 Download Options")
            
            if st.session_state.cleaned_df is not None:
                # Download cleaned CSV
                csv_data = st.session_state.cleaned_df.to_csv(index=False)
                st.download_button(
                    label="📥 Download Cleaned CSV",
                    data=csv_data,
                    file_name=f"cleaned_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
                
                # Download cleaned Excel
                buffer = BytesIO()
                st.session_state.cleaned_df.to_excel(buffer, index=False)
                buffer.seek(0)
                st.download_button(
                    label="📥 Download Cleaned Excel",
                    data=buffer,
                    file_name=f"cleaned_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
    
    # Main Content
    if not st.session_state.data_loaded:
        st.info("👈 Please upload a file or generate sample data from the sidebar to get started!")
        return
    
    if st.session_state.original_df is not None:
        # Create tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📈 Dashboard",
            "📋 Data Preview",
            "🔍 Before & After",
            "📊 Visualizations",
            "💡 Business Insights"
        ])
        
        # ==================== TAB 1: DASHBOARD ====================
        with tab1:
            if st.session_state.cleaning_summary is not None:
                summary = st.session_state.cleaning_summary
                
                st.subheader("🎯 Cleaning Summary")
                
                col1, col2, col3, col4, col5 = st.columns(5)
                
                with col1:
                    st.metric(
                        "📊 Quality Score",
                        f"{summary['quality_score']:.1f}%",
                        help="Overall data quality percentage"
                    )
                
                with col2:
                    st.metric(
                        "🗑️ Duplicates Removed",
                        summary['duplicates_removed'],
                        help="Number of duplicate rows removed"
                    )
                
                with col3:
                    st.metric(
                        "📝 Initial Rows",
                        f"{summary['initial_rows']:,}",
                        help="Original number of rows"
                    )
                
                with col4:
                    st.metric(
                        "✅ Final Rows",
                        f"{summary['final_rows']:,}",
                        help="Rows after cleaning"
                    )
                
                with col5:
                    st.metric(
                        "🏥 Missing Values Fixed",
                        summary['initial_missing'],
                        help="Total null values handled"
                    )
                
                st.markdown("---")
                
                # Quality Score Gauge
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    fig_gauge = go.Figure(data=[
                        go.Indicator(
                            mode="gauge+number+delta",
                            value=summary['quality_score'],
                            title={'text': "Data Quality Score"},
                            domain={'x': [0, 1], 'y': [0, 1]},
                            gauge={
                                'axis': {'range': [None, 100]},
                                'bar': {'color': "darkblue"},
                                'steps': [
                                    {'range': [0, 50], 'color': "#ff6b6b"},
                                    {'range': [50, 75], 'color': "#ffa500"},
                                    {'range': [75, 100], 'color': "#51cf66"}
                                ],
                                'threshold': {
                                    'line': {'color': "red", 'width': 4},
                                    'thickness': 0.75,
                                    'value': 90
                                }
                            }
                        )
                    ])
                    fig_gauge.update_layout(height=300, margin=dict(l=0, r=0, b=0, t=30))
                    st.plotly_chart(fig_gauge, use_container_width=True)
                
                with col2:
                    st.markdown("""
                    ### Quality Interpretation
                    - 🟢 **90-100%**: Excellent
                    - 🟡 **75-89%**: Good
                    - 🟠 **50-74%**: Fair
                    - 🔴 **Below 50%**: Needs Work
                    """)
                
                st.markdown("---")
                
                # Missing Values Report
                st.subheader("📋 Missing Values Report")
                if summary['missing_data_by_column']:
                    missing_df = pd.DataFrame(
                        list(summary['missing_data_by_column'].items()),
                        columns=['Column', 'Missing Values']
                    )
                    st.dataframe(missing_df, use_container_width=True, hide_index=True)
                else:
                    st.success("✅ No missing values found in cleaned data!")
                
                st.markdown("---")
                
                # Outliers Report
                st.subheader("⚠️ Outliers Detected")
                if summary['outliers_info']:
                    outliers_df = pd.DataFrame([
                        {
                            'Column': col,
                            'Outlier Count': info['count'],
                            'Percentage': f"{info['percentage']:.2f}%"
                        }
                        for col, info in summary['outliers_info'].items()
                    ])
                    st.dataframe(outliers_df, use_container_width=True, hide_index=True)
            else:
                st.info("🔄 Please start data cleaning to see the dashboard!")
        
        # ==================== TAB 2: DATA PREVIEW ====================
        with tab2:
            st.subheader("📄 Original Data")
            st.dataframe(
                st.session_state.original_df.head(50),
                use_container_width=True,
                height=400
            )
            st.caption(f"Showing first 50 rows of {len(st.session_state.original_df):,} total rows")
            
            if st.session_state.cleaned_df is not None:
                st.markdown("---")
                st.subheader("✅ Cleaned Data")
                st.dataframe(
                    st.session_state.cleaned_df.head(50),
                    use_container_width=True,
                    height=400
                )
                st.caption(f"Showing first 50 rows of {len(st.session_state.cleaned_df):,} total rows")
        
        # ==================== TAB 3: BEFORE & AFTER ====================
        with tab3:
            if st.session_state.cleaned_df is not None:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("❌ Before Cleaning")
                    original_info = {
                        'Total Rows': len(st.session_state.original_df),
                        'Total Columns': len(st.session_state.original_df.columns),
                        'Missing Values': st.session_state.original_df.isnull().sum().sum(),
                        'Duplicates': len(st.session_state.original_df) - len(st.session_state.original_df.drop_duplicates()),
                        'Data Types': len(st.session_state.original_df.dtypes.unique())
                    }
                    for key, value in original_info.items():
                        st.metric(key, f"{value:,}" if isinstance(value, int) else value)
                
                with col2:
                    st.subheader("✅ After Cleaning")
                    cleaned_info = {
                        'Total Rows': len(st.session_state.cleaned_df),
                        'Total Columns': len(st.session_state.cleaned_df.columns),
                        'Missing Values': st.session_state.cleaned_df.isnull().sum().sum(),
                        'Duplicates': 0,
                        'Data Types': len(st.session_state.cleaned_df.dtypes.unique())
                    }
                    for key, value in cleaned_info.items():
                        st.metric(key, f"{value:,}" if isinstance(value, int) else value)
                
                st.markdown("---")
                st.subheader("📊 Comparison Chart")
                
                comparison_data = {
                    'Metric': ['Rows', 'Missing Values', 'Duplicates'],
                    'Before': [
                        len(st.session_state.original_df),
                        st.session_state.original_df.isnull().sum().sum(),
                        len(st.session_state.original_df) - len(st.session_state.original_df.drop_duplicates())
                    ],
                    'After': [
                        len(st.session_state.cleaned_df),
                        st.session_state.cleaned_df.isnull().sum().sum(),
                        0
                    ]
                }
                comparison_df = pd.DataFrame(comparison_data)
                
                fig = px.bar(
                    comparison_df,
                    x='Metric',
                    y=['Before', 'After'],
                    barmode='group',
                    title='Data Quality Metrics: Before vs After',
                    labels={'value': 'Count'},
                    color_discrete_map={'Before': '#ff6b6b', 'After': '#51cf66'}
                )
                fig.update_layout(height=400, hovermode='x unified')
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("🔄 Please complete data cleaning to see the comparison!")
        
        # ==================== TAB 4: VISUALIZATIONS ====================
        with tab4:
            if st.session_state.cleaned_df is not None:
                df = st.session_state.cleaned_df
                
                col1, col2 = st.columns(2)
                
                # Sales by Region
                with col1:
                    if 'Region' in df.columns and 'Sales' in df.columns:
                        sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
                        fig = px.pie(
                            values=sales_by_region.values,
                            names=sales_by_region.index,
                            title="Sales Distribution by Region",
                            hole=0.3
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                # Revenue by Category
                with col2:
                    if 'Product Category' in df.columns and 'Revenue' in df.columns:
                        revenue_by_cat = df.groupby('Product Category')['Revenue'].sum().sort_values(ascending=False)
                        fig = px.bar(
                            x=revenue_by_cat.index,
                            y=revenue_by_cat.values,
                            title="Revenue by Product Category",
                            labels={'x': 'Category', 'y': 'Revenue'},
                            color=revenue_by_cat.values,
                            color_continuous_scale='Viridis'
                        )
                        fig.update_layout(height=400, xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                col1, col2 = st.columns(2)
                
                # Sales Distribution
                with col1:
                    if 'Sales' in df.columns:
                        fig = px.histogram(
                            df,
                            x='Sales',
                            nbins=30,
                            title="Sales Distribution",
                            labels={'Sales': 'Sales Amount'},
                            color_discrete_sequence=['#667eea']
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
                
                # Revenue Distribution
                with col2:
                    if 'Revenue' in df.columns:
                        fig = px.histogram(
                            df,
                            x='Revenue',
                            nbins=30,
                            title="Revenue Distribution",
                            labels={'Revenue': 'Revenue Amount'},
                            color_discrete_sequence=['#764ba2']
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
                
                # Correlation Heatmap
                st.markdown("---")
                # Select any numeric dtype (more robust than explicit int/float names)
                numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
                # Remove columns with no variance (constant values) since correlation is undefined
                if len(numeric_cols) > 1:
                    num_df = df[numeric_cols].loc[:, df[numeric_cols].nunique(dropna=True) > 1]
                    if num_df.shape[1] > 1:
                        correlation = num_df.corr()
                        # Replace NaNs (from constant cols or other issues) with 0 for plotting
                        corr_plot = correlation.fillna(0)
                        fig = px.imshow(
                            corr_plot,
                            labels=dict(color="Correlation"),
                            title="Correlation Heatmap",
                            color_continuous_scale='RdBu',
                            zmin=-1, zmax=1
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Not enough numeric columns with variance to compute a correlation heatmap.")
                
                # Time Series (if Date column exists)
                if 'Date' in df.columns:
                    st.markdown("---")
                    daily_sales = df.groupby(df['Date'].dt.date).agg({
                        'Sales': 'sum',
                        'Revenue': 'sum'
                    }).reset_index()
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=daily_sales['Date'],
                        y=daily_sales['Sales'],
                        mode='lines+markers',
                        name='Sales',
                        line=dict(color='#667eea', width=2)
                    ))
                    fig.add_trace(go.Scatter(
                        x=daily_sales['Date'],
                        y=daily_sales['Revenue'],
                        mode='lines+markers',
                        name='Revenue',
                        line=dict(color='#764ba2', width=2)
                    ))
                    fig.update_layout(
                        title="Sales & Revenue Trend Over Time",
                        xaxis_title="Date",
                        yaxis_title="Amount",
                        hovermode='x unified',
                        height=400
                    )
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("🔄 Please complete data cleaning to see visualizations!")
        
        # ==================== TAB 5: BUSINESS INSIGHTS ====================
        with tab5:
            if st.session_state.cleaned_df is not None:
                df = st.session_state.cleaned_df
                
                st.subheader("💡 Automated Business Insights")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### 📈 Top Insights")
                    
                    insights = []
                    
                    # Insight 1: Top Region
                    if 'Region' in df.columns and 'Sales' in df.columns:
                        top_region = df.groupby('Region')['Sales'].sum().idxmax()
                        top_sales = df.groupby('Region')['Sales'].sum().max()
                        insights.append(f"🏆 Top performing region: **{top_region}** (${top_sales:,.2f} in sales)")
                    
                    # Insight 2: Top Category
                    if 'Product Category' in df.columns and 'Revenue' in df.columns:
                        top_category = df.groupby('Product Category')['Revenue'].sum().idxmax()
                        top_revenue = df.groupby('Product Category')['Revenue'].sum().max()
                        insights.append(f"🎯 Most profitable category: **{top_category}** (${top_revenue:,.2f})")
                    
                    # Insight 3: Average Sales
                    if 'Sales' in df.columns:
                        avg_sales = df['Sales'].mean()
                        insights.append(f"📊 Average sales per transaction: **${avg_sales:,.2f}**")
                    
                    # Insight 4: Total Revenue
                    if 'Revenue' in df.columns:
                        total_revenue = df['Revenue'].sum()
                        insights.append(f"💰 Total revenue: **${total_revenue:,.2f}**")
                    
                    # Insight 5: Customer Count
                    if 'Customer Name' in df.columns:
                        unique_customers = df['Customer Name'].nunique()
                        insights.append(f"👥 Total unique customers: **{unique_customers:,}**")
                    
                    for i, insight in enumerate(insights, 1):
                        st.write(f"{i}. {insight}")
                
                with col2:
                    st.markdown("### 📋 Data Quality Summary")
                    
                    if st.session_state.cleaning_summary:
                        summary = st.session_state.cleaning_summary
                        quality = summary['quality_score']
                        
                        if quality >= 90:
                            status = "🟢 Excellent"
                        elif quality >= 75:
                            status = "🟡 Good"
                        elif quality >= 50:
                            status = "🟠 Fair"
                        else:
                            status = "🔴 Needs Improvement"
                        
                        st.write(f"**Overall Quality:** {status}")
                        st.write(f"**Quality Score:** {quality:.1f}%")
                        st.write(f"**Duplicates Removed:** {summary['duplicates_removed']}")
                        st.write(f"**Missing Values Fixed:** {summary['initial_missing']}")
                        st.write(f"**Data Points Processed:** {summary['final_rows']:,}")
                
                st.markdown("---")
                st.markdown("### 🎯 Recommendations")
                
                recommendations = []
                
                # Recommendation 1: Data Quality
                if st.session_state.cleaning_summary and st.session_state.cleaning_summary['quality_score'] < 80:
                    recommendations.append("📝 Consider implementing data validation rules at entry points to improve data quality")
                
                # Recommendation 2: High outliers
                if st.session_state.cleaning_summary and any(v['percentage'] > 5 for v in st.session_state.cleaning_summary['outliers_info'].values()):
                    recommendations.append("⚠️ Review high-value outliers to ensure they are valid transactions")
                
                # Recommendation 3: Focus area
                if 'Region' in df.columns and 'Sales' in df.columns:
                    weak_region = df.groupby('Region')['Sales'].sum().idxmin()
                    recommendations.append(f"🎯 Focus on improving sales in the {weak_region} region")
                
                # Recommendation 4: Category opportunity
                if 'Product Category' in df.columns:
                    low_category = df['Product Category'].value_counts().idxmin()
                    recommendations.append(f"📈 Explore growth opportunities in the {low_category} category")
                
                if recommendations:
                    for i, rec in enumerate(recommendations, 1):
                        st.write(f"{i}. {rec}")
                else:
                    st.success("✅ Data looks great! No specific recommendations needed.")
            else:
                st.info("🔄 Please complete data cleaning to see business insights!")

def generate_sample_dirty_data(n_rows=1000):
    """Generate a sample dirty dataset"""
    np.random.seed(42)
    
    regions = ['North', 'South', 'East', 'West', 'Central', 'northeast', 'SOUTH', '  North  ']
    categories = ['Electronics', 'Furniture', 'Clothing', 'Food', 'Beauty', 'electronics ', '  FURNITURE']
    first_names = ['John', 'Jane', 'Mike', 'Sarah', 'Tom', 'Emma', 'David', 'Lisa', 'john', 'JANE']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'smith ', '  JOHNSON']
    
    data = {
        'Customer Name': [f"{np.random.choice(first_names)}  {np.random.choice(last_names)}" for _ in range(n_rows)],
        'Email': [
            f"user{i}@" + (np.random.choice(['gmail.com', 'yahoo.com', 'outlook.com', 'invalid', 'test@', '@gmail', '']))
            for i in range(n_rows)
        ],
        'Region': [np.random.choice(regions) for _ in range(n_rows)],
        'Sales': np.random.choice([np.nan, 0] * 3 + list(np.random.uniform(50, 5000, n_rows // 2))).astype(float),
        'Revenue': np.random.choice([np.nan] * 5 + list(np.random.uniform(100, 10000, n_rows - 5))).astype(float),
        'Date': pd.date_range('2024-01-01', periods=n_rows, freq='h').tolist() + 
            pd.date_range('2024-01-01', periods=n_rows - len(pd.date_range('2024-01-01', periods=n_rows, freq='h')), freq='d').tolist(),
        'Product Category': [np.random.choice(categories) for _ in range(n_rows)]
    }
    
    df = pd.DataFrame(data).head(n_rows)
    
    # Add duplicates
    df = pd.concat([df, df.sample(50)], ignore_index=True)
    
    # Add some date format inconsistencies
    df.loc[df.index[:50], 'Date'] = df.loc[df.index[:50], 'Date'].astype(str).str[:10]
    
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    main()
