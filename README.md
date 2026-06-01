# 📊 Data Cleaning & Reporting Automation Dashboard

A professional-grade **interactive dashboard** built with Streamlit that automates data cleaning, preprocessing, and report generation workflows for business datasets. This project demonstrates comprehensive data quality management and business intelligence automation.

---

## 🎯 Project Objective

Transform messy, real-world business datasets into clean, analyzable data through automated workflows. The dashboard enables users to:
- Upload or generate sample datasets
- Automatically clean and preprocess data
- Generate comprehensive quality reports
- Visualize data insights with interactive charts
- Download cleaned datasets and reports

---

## ✨ Key Features

### 1. **Data Upload & Handling**
- 📤 Upload CSV or Excel files
- 🎲 Generate sample messy dataset (1000+ rows) if no file uploaded
- Support for business-critical columns:
  - Customer Name
  - Email Address
  - Geographic Region
  - Sales Amount
  - Revenue
  - Transaction Date
  - Product Category

### 2. **Automated Data Cleaning Pipeline**
Intelligently handles all common data quality issues:
- ❌ **Missing Values**: Fills numeric columns with median, text with "Unknown"
- 🔄 **Duplicate Rows**: Automatically detects and removes duplicates
- 📅 **Date Formatting**: Converts multiple date formats (YYYY-MM-DD, MM/DD/YYYY, DD-MM-YYYY) to standard format
- 📝 **Text Normalization**: Removes extra spaces, standardizes capitalization
- ✉️ **Email Validation**: Cleans email addresses, validates format, marks invalid emails
- 🔢 **Numeric Validation**: Converts to proper numeric types, removes negative values, clamps outliers
- 🗺️ **Region Standardization**: Maps regional values to valid categories
- ⚠️ **Outlier Detection**: Identifies unusual values using IQR method

### 3. **Data Preprocessing**
- ✅ Data type conversion and validation
- 📋 Column standardization
- 🔤 Text normalization (trimming, case conversion)
- 📊 Outlier detection using statistical methods
- 📈 Data validation summary with detailed metrics

### 4. **Comprehensive Reporting**
- 📑 Automated cleaning summary report
- 📋 Missing values detailed report
- 🔄 Duplicate records identification
- 📊 Statistical summary (mean, median, std dev)
- 🎯 Data quality score (0-100%)
- 👀 Before/After dataset preview with comparison

### 5. **Interactive Dashboard Features**
- 📊 KPI cards with key metrics
- ⚙️ Intuitive sidebar controls
- 🔀 Before vs After cleaning comparison
- 📈 Interactive charts with hover tooltips
- 💾 One-click download buttons
- 🎨 Professional dark modern theme
- 📱 Fully responsive layout

### 6. **Rich Visualizations**
- 📊 **Bar Charts**: Sales and revenue by category
- 🥧 **Pie Charts**: Sales distribution by region
- 📈 **Histograms**: Sales and revenue distributions
- 🔥 **Heatmaps**: Correlation analysis between numeric columns
- 📉 **Time Series**: Sales and revenue trends over time
- 📋 **Missing Value Charts**: Visual representation of data gaps
- 🎯 **Quality Indicators**: Dashboard-style metric cards

### 7. **Professional UI/UX**
- 🎨 Modern dark theme with gradient accents
- 🎯 Tab-based navigation (Dashboard, Preview, Comparison, Visualizations, Insights)
- 📊 KPI cards with color-coded metrics
- 🎪 Responsive grid layout for all screen sizes
- 🔤 Beginner-friendly interface with helpful tooltips
- ✨ Professional branding and typography

### 8. **Automated Business Insights**
- 🏆 Top performing regions and categories
- 💰 Revenue and sales aggregations
- 👥 Customer count and unique customer analysis
- 📈 Trend analysis and growth opportunities
- 🎯 Actionable recommendations
- ⚠️ Data quality alerts and improvement suggestions

---

## 🛠️ Technologies Used

| Category | Technologies |
|----------|-------------|
| **Frontend Framework** | Streamlit 1.40.2 |
| **Data Processing** | Pandas 2.1.1, NumPy 1.24.3 |
| **Data Visualization** | Plotly 5.17.0 |
| **File Handling** | OpenPyXL 3.11.0 |
| **Date Handling** | Python-dateutil 2.8.2 |
| **Language** | Python 3.8+ |

---

## 📁 Project Structure

```
data analytics_t4/
├── app.py                      # Main Streamlit application
├── sample_dirty_data.csv       # Sample messy dataset (1000+ rows)
├── generate_sample_data.py     # Script to generate sample data
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

### File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Main application with all dashboard functionality, data cleaning logic, and visualizations (700+ lines) |
| `sample_dirty_data.csv` | Pre-generated dataset with 1000+ rows containing realistic data quality issues |
| `generate_sample_data.py` | Python script to regenerate or customize the sample dataset |
| `requirements.txt` | All required Python packages with pinned versions |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download Project
```bash
# Navigate to project directory
cd path/to/data\ analytics_t4
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The dashboard will open in your default browser at `http://localhost:8501`

---

## 📖 How to Use

### Getting Started

1. **Launch the Dashboard**
   ```bash
   streamlit run app.py
   ```

2. **Choose Data Source** (Sidebar)
   - 📤 Upload your own CSV/Excel file, OR
   - 🎲 Click "Generate Sample Dataset" to use pre-built messy data

3. **Start Cleaning**
   - Click 🧹 "Start Data Cleaning" button
   - Wait for automated cleaning pipeline to complete
   - You'll see success notification when done

### Exploring Results

#### Dashboard Tab 📈
- View overall data quality score
- See metrics on duplicates removed and missing values fixed
- Review missing values report
- Check outliers detection results

#### Data Preview Tab 📋
- Compare original vs cleaned data side-by-side
- Scroll through 50-row previews
- See full row counts for context

#### Before & After Tab 🔀
- Side-by-side metric comparison
- Visual bar charts showing improvements
- Quick ROI view of cleaning operations

#### Visualizations Tab 📊
- **Sales by Region**: Pie chart showing regional performance
- **Revenue by Category**: Bar chart of category profitability
- **Sales Distribution**: Histogram showing sales patterns
- **Revenue Distribution**: Histogram showing revenue patterns
- **Correlation Heatmap**: Shows relationships between numeric columns
- **Time Series**: Sales and revenue trends over time

#### Business Insights Tab 💡
- Top performing regions and categories
- Average transaction values
- Total revenue calculations
- Unique customer counts
- Actionable recommendations for improvement

### Downloading Results

- 📥 **Download Cleaned CSV**: Standard CSV format for Excel/databases
- 📥 **Download Cleaned Excel**: XLSX format with formatting preserved
- Files are timestamped for version control

---

## 🔄 Automation Workflow Explained

### Data Cleaning Pipeline

```
┌─────────────────────────────────────────┐
│ 1. INPUT: Messy Data                    │
│    - Duplicates, missing values         │
│    - Inconsistent formatting            │
│    - Invalid entries                    │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 2. DUPLICATE REMOVAL                    │
│    ✓ Identifies & removes exact copies  │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 3. MISSING VALUE HANDLING               │
│    ✓ Median fill for numeric columns    │
│    ✓ "Unknown" fill for text            │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 4. EMAIL CLEANING & VALIDATION          │
│    ✓ Trim whitespace                    │
│    ✓ Convert to lowercase               │
│    ✓ Regex validation                   │
│    ✓ Mark invalid emails                │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 5. DATE FORMAT STANDARDIZATION          │
│    ✓ Auto-detect multiple formats      │
│    ✓ Convert to YYYY-MM-DD             │
│    ✓ Fill missing dates with today     │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 6. NUMERIC COLUMN CLEANING              │
│    ✓ Type conversion                    │
│    ✓ Remove negative values             │
│    ✓ Clamp outliers                     │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 7. TEXT NORMALIZATION                   │
│    ✓ Trim whitespace                    │
│    ✓ Title case conversion              │
│    ✓ Consistent formatting              │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 8. REGION VALIDATION                    │
│    ✓ Map to valid region set            │
│    ✓ Mark unknown regions               │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 9. OUTLIER DETECTION (IQR Method)       │
│    ✓ Calculate Q1, Q3, IQR              │
│    ✓ Flag values outside bounds         │
│    ✓ Generate outlier report            │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ 10. QUALITY SCORING                     │
│    ✓ Calculate quality percentage       │
│    ✓ Factor in null cells & duplicates  │
│    ✓ Generate quality score (0-100%)    │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│ OUTPUT: Clean Data + Report             │
│    ✓ Validated dataset                  │
│    ✓ Detailed metrics                   │
│    ✓ Quality indicators                 │
│    ✓ Actionable insights                │
└─────────────────────────────────────────┘
```

### Data Quality Scoring

The quality score is calculated as:
```
Quality Score = 100 - (
    (Null Cells / Total Cells) × 50 +
    (Duplicate Percentage) × 0.5
)

Range: 0-100%
- 90-100%: Excellent ✅
-  75-89%: Good ✅
-  50-74%: Fair ⚠️
-   <50%: Needs Work 🔴
```

---

## 📊 Dashboard Screenshots Section

### Main Dashboard View
The dashboard features:
- **Top Section**: Five KPI cards showing quality score, duplicates removed, row counts, and missing values fixed
- **Quality Score Gauge**: Large gauge chart with color zones (green for good, red for poor)
- **Reports Section**: Detailed tables for missing values and outliers
- **Professional Dark Theme**: Easy on the eyes with purple/blue accents

### Data Preview Tab
- Original data table with scroll capability
- Cleaned data table for comparison
- Row count indicators
- Responsive column layout

### Before & After Comparison
- Side-by-side metric cards
- Bar chart comparing key metrics
- Visual representation of cleaning impact

### Visualizations Tab
- Interactive Plotly charts
- Hover tooltips for detailed data
- Multiple chart types for comprehensive analysis
- Time series trending

### Business Insights Tab
- Automated insights box highlighting key findings
- Recommendations box with actionable suggestions
- Quality summary metrics
- Professional formatting and explanations

---

## 🎓 Data Cleaning Techniques Demonstrated

| Technique | Implementation | Business Impact |
|-----------|----------------|-----------------|
| **Duplicate Removal** | Exact row matching | Prevents double-counting in analytics |
| **Missing Value Imputation** | Median for numeric, "Unknown" for text | Maintains dataset size for analysis |
| **Email Validation** | Regex pattern matching | Ensures communication capability |
| **Date Standardization** | Multi-format detection | Enables time-series analysis |
| **Outlier Detection** | IQR statistical method | Identifies anomalies and fraud |
| **Text Normalization** | Case and whitespace handling | Improves data consistency |
| **Type Conversion** | Explicit casting with validation | Enables proper calculations |
| **Range Clamping** | Min/max bounds enforcement | Removes invalid extreme values |

---

## 💡 Business Use Cases

### 1. **E-Commerce Data Cleaning**
- Clean customer transaction records
- Identify invalid emails for communication
- Detect duplicate orders
- Analyze regional sales performance

### 2. **CRM Data Preparation**
- Standardize customer contact information
- Remove duplicate customer records
- Validate email addresses for campaigns
- Prepare data for import to CRM systems

### 3. **Financial Data Processing**
- Clean transaction records
- Detect outlier transactions (potential fraud)
- Validate date formats for compliance
- Prepare data for financial reporting

### 4. **Marketing Analytics**
- Clean campaign data before analysis
- Segment customers by region
- Identify product category trends
- Generate actionable insights

### 5. **Data Quality Audits**
- Assess data quality across datasets
- Generate compliance reports
- Track data quality improvements over time
- Identify problematic data sources

---

## 🔧 Configuration & Customization

### Modifying Data Cleaning Rules

Edit functions in `app.py`:

```python
# Example: Modify email validation regex
def clean_emails(df):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    # Add your custom validation logic here
```

### Adding New Data Columns

1. Update `generate_sample_data.py` with new column
2. Modify cleaning functions to handle the new column
3. Add visualizations for new insights

### Changing Color Scheme

Modify CSS in the app:
```python
st.markdown("""
    <style>
    .metric-card {
        background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
    }
    </style>
""", unsafe_allow_html=True)
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Module not found error** | Run `pip install -r requirements.txt` |
| **Port 8501 already in use** | Run `streamlit run app.py --server.port 8502` |
| **CSV not loading** | Ensure CSV has UTF-8 encoding and standard format |
| **Visualizations not showing** | Check that columns exist and have numeric data |
| **Date parsing fails** | Add new date format to `fix_date_format()` function |

---

## 📈 Expected Outcomes

### What You'll Achieve:
✅ **1000+ rows** of cleaned business data
✅ **70-95%** data quality score typical
✅ **50-150** duplicate rows removed
✅ **200-500** missing values handled
✅ **Professional** dashboards and charts
✅ **Downloadable** cleaned datasets
✅ **Actionable** business insights

### Sample Metrics:
- Before: 1,280 rows with 300+ missing values and 80 duplicates
- After: 1,200 rows with 0 duplicates and 0 critical missing values
- Quality Score: 92% (Excellent)

---

## 📚 Learning Outcomes

By working with this project, you'll learn:

### Data Cleaning & Preprocessing
- Handling missing values intelligently
- Detecting and removing duplicates
- Text normalization techniques
- Date format standardization
- Outlier detection (IQR method)

### Data Visualization
- Creating interactive Plotly charts
- Building correlation heatmaps
- Time series visualization
- Multi-chart dashboards

### Dashboard Development
- Streamlit framework fundamentals
- Session state management
- Tab-based UI organization
- File upload handling
- Export functionality

### Business Analytics
- KPI calculation and presentation
- Data quality metrics
- Automated insight generation
- Actionable recommendations

---

## 🤝 Contributing

Feel free to:
- Add new data cleaning techniques
- Enhance visualizations
- Add new business metrics
- Improve UI/UX
- Add support for more file formats

---

## 📝 Project Features Summary

| Feature | Status | Level |
|---------|--------|-------|
| Data Upload | ✅ Complete | Production |
| Sample Data Generation | ✅ Complete | Production |
| Automated Cleaning | ✅ Complete | Production |
| Quality Scoring | ✅ Complete | Production |
| Data Validation | ✅ Complete | Production |
| Visualizations | ✅ Complete | Production |
| Business Insights | ✅ Complete | Production |
| Export Functionality | ✅ Complete | Production |
| Professional UI | ✅ Complete | Production |
| Responsive Design | ✅ Complete | Production |

---

## 📞 Support & Questions

For issues or questions:
1. Check the troubleshooting section above
2. Review the code comments in `app.py`
3. Refer to official documentation:
   - [Streamlit Docs](https://docs.streamlit.io)
   - [Pandas Docs](https://pandas.pydata.org/docs)
   - [Plotly Docs](https://plotly.com/python)

---

## 📄 License

This project is available for educational and commercial use.

---

## 🎯 Conclusion

This **Data Cleaning & Reporting Automation Dashboard** demonstrates:
- ✅ Professional data cleaning workflows
- ✅ Enterprise-grade data validation
- ✅ Interactive dashboard development
- ✅ Business intelligence automation
- ✅ Production-ready Python code
- ✅ Internship-level project complexity

Perfect for portfolios, interviews, and real-world data processing needs!

---

**Last Updated:** May 2026  
**Version:** 1.0  
**Status:** Production Ready ✅
