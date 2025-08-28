import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from scraper_simple import generate_sample_data

# Page configuration
st.set_page_config(
    page_title="Interview Question Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .company-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .question-link {
        color: #1f77b4;
        text-decoration: none;
        font-weight: bold;
    }
    .question-link:hover {
        text-decoration: underline;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load interview questions data"""
    try:
        df = pd.read_csv('sample_interview_questions.csv')
    except FileNotFoundError:
        # Generate sample data if file doesn't exist
        sample_data = generate_sample_data()
        df = pd.DataFrame(sample_data)
        df.to_csv('sample_interview_questions.csv', index=False)
    return df

def get_company_insights_data():
    """Get comprehensive company insights data for Indian market - New Grad Focus"""
    company_insights = {
        'Google': {
            'industry': 'Technology',
            'company_size': '156,000+ employees globally',
            'india_offices': 'Bangalore, Hyderabad, Mumbai, Gurgaon',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Coding Problems', 'Problem Solving'],
            'common_topics': ['Arrays', 'Strings', 'Dynamic Programming', 'Trees', 'Graphs', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 30, 'Medium': 50, 'Hard': 20},
            'interview_tips': 'Focus on clean code, optimization, and algorithmic thinking. Google new grad interviews emphasize data structures, algorithms, and coding problems. Strong emphasis on Googleyness and cultural fit. No system design for new grads.',
            'salary_range': '₹25L - ₹45L+ (New Grad)',
            'work_culture': 'Innovative, data-driven, emphasis on technical excellence. Great work-life balance and benefits.',
            'notable_products': ['Search', 'Gmail', 'Maps', 'YouTube', 'Android', 'Chrome', 'Google Pay'],
            'tech_stack': ['Python', 'Java', 'C++', 'Go', 'JavaScript', 'BigQuery', 'TensorFlow'],
            'india_specific': 'Google India focuses on local products like Google Pay, YouTube India, and Android development for Indian market.'
        },
        'Microsoft': {
            'industry': 'Technology',
            'company_size': '221,000+ employees globally',
            'india_offices': 'Hyderabad, Bangalore, Noida, Mumbai',
            'interview_rounds': '3-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Object-Oriented Programming', 'Problem Solving'],
            'common_topics': ['Arrays', 'Strings', 'Linked Lists', 'Trees', 'Graphs', 'Dynamic Programming'],
            'difficulty_distribution': {'Easy': 35, 'Medium': 45, 'Hard': 20},
            'interview_tips': 'Strong emphasis on clean code, data structures, and algorithms. Focus on problem-solving approach. Microsoft new grad interviews are coding-heavy with some behavioral questions. No system design.',
            'salary_range': '₹22L - ₹40L+ (New Grad)',
            'work_culture': 'Collaborative, growth-oriented, emphasis on learning and development. Excellent benefits and work environment.',
            'notable_products': ['Windows', 'Office', 'Azure', 'Xbox', 'Teams', 'Visual Studio', 'LinkedIn'],
            'tech_stack': ['C#', '.NET', 'Azure', 'TypeScript', 'PowerShell', 'SQL Server'],
            'india_specific': 'Microsoft India is a major R&D center with focus on Azure, Office, and Windows development.'
        },
        'Amazon': {
            'industry': 'E-commerce & Technology',
            'company_size': '1.6M+ employees globally',
            'india_offices': 'Bangalore, Hyderabad, Chennai, Delhi, Mumbai, Pune',
            'interview_rounds': '3-4 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Leadership Principles'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 40, 'Medium': 40, 'Hard': 20},
            'interview_tips': 'Focus on data structures, algorithms, and leadership principles. Amazon new grad interviews emphasize coding problems and behavioral questions. Strong emphasis on customer obsession and operational excellence. No system design.',
            'salary_range': '₹24L - ₹42L+ (New Grad)',
            'work_culture': 'Fast-paced, customer-centric, data-driven decision making. High performance culture with great opportunities.',
            'notable_products': ['Amazon.in', 'AWS', 'Prime', 'Kindle', 'Alexa', 'Amazon Pay'],
            'tech_stack': ['Java', 'Python', 'AWS', 'DynamoDB', 'Lambda', 'S3', 'EC2'],
            'india_specific': 'Amazon India is a major hub for e-commerce, AWS, and Alexa development. Strong focus on Indian market needs.'
        },
        'Apple': {
            'industry': 'Technology & Consumer Electronics',
            'company_size': '164,000+ employees globally',
            'india_offices': 'Hyderabad, Bangalore, Mumbai',
            'interview_rounds': '4-8 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Clean Code'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Bit Manipulation'],
            'difficulty_distribution': {'Easy': 30, 'Medium': 50, 'Hard': 20},
            'interview_tips': 'Focus on clean code, data structures, and algorithms. Apple new grad interviews emphasize problem-solving and attention to detail. Strong emphasis on quality and user experience. No system design.',
            'salary_range': '₹28L - ₹50L+ (New Grad)',
            'work_culture': 'Design-focused, innovative, emphasis on quality and user experience. Excellent work environment and benefits.',
            'notable_products': ['iPhone', 'iPad', 'Mac', 'Apple Watch', 'AirPods', 'iOS', 'macOS', 'Apple Maps'],
            'tech_stack': ['Swift', 'Objective-C', 'iOS', 'macOS', 'Xcode', 'Core Data', 'Metal'],
            'india_specific': 'Apple India focuses on iOS development, Maps, and services for the Indian market.'
        },
        'Meta': {
            'industry': 'Technology & Social Media',
            'company_size': '87,000+ employees globally',
            'india_offices': 'Bangalore, Hyderabad, Mumbai',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Optimization'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 25, 'Medium': 50, 'Hard': 25},
            'interview_tips': 'Focus on data structures, algorithms, and optimization. Meta new grad interviews emphasize coding problems and problem-solving approach. Strong emphasis on innovation and impact. No system design.',
            'salary_range': '₹25L - ₹45L+ (New Grad)',
            'work_culture': 'Fast-moving, impact-driven, emphasis on connecting people. Great opportunities for innovation.',
            'notable_products': ['Facebook', 'Instagram', 'WhatsApp', 'Messenger', 'Oculus', 'Threads'],
            'tech_stack': ['React', 'React Native', 'PHP', 'Python', 'Hack', 'GraphQL', 'PyTorch'],
            'india_specific': 'Meta India is a major hub for WhatsApp, Instagram, and AI development. Strong focus on Indian market and connectivity.'
        },
        'Netflix': {
            'industry': 'Entertainment & Streaming',
            'company_size': '12,000+ employees globally',
            'india_offices': 'Mumbai, Bangalore',
            'interview_rounds': '2-3 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Performance'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Optimization'],
            'difficulty_distribution': {'Easy': 20, 'Medium': 50, 'Hard': 30},
            'interview_tips': 'Focus on data structures, algorithms, and performance optimization. Netflix new grad interviews emphasize coding problems and efficiency. Strong emphasis on data-driven decisions. No system design.',
            'salary_range': '₹30L - ₹55L+ (New Grad)',
            'work_culture': 'Freedom and responsibility, high performance, data-driven culture. Excellent work environment.',
            'notable_products': ['Netflix Streaming', 'Netflix Originals', 'Recommendation Engine', 'CDN'],
            'tech_stack': ['Java', 'Python', 'React', 'Node.js', 'AWS', 'Kafka', 'Cassandra'],
            'india_specific': 'Netflix India focuses on local content, recommendation systems, and streaming optimization for Indian users.'
        },
        'Adobe': {
            'industry': 'Software & Creative Tools',
            'company_size': '29,000+ employees globally',
            'india_offices': 'Bangalore, Noida',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Clean Code'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Bit Manipulation'],
            'difficulty_distribution': {'Easy': 35, 'Medium': 45, 'Hard': 20},
            'interview_tips': 'Focus on data structures, algorithms, and clean code. Adobe new grad interviews emphasize problem-solving and code quality. Strong emphasis on creativity and innovation. No system design.',
            'salary_range': '₹20L - ₹35L+ (New Grad)',
            'work_culture': 'Creative, innovative, emphasis on design and user experience. Great work-life balance.',
            'notable_products': ['Photoshop', 'Illustrator', 'Premiere Pro', 'Creative Cloud', 'Acrobat'],
            'tech_stack': ['C++', 'JavaScript', 'Python', 'Adobe Creative SDK', 'AWS', 'React'],
            'india_specific': 'Adobe India is a major R&D center for Creative Cloud and Document Cloud products.'
        },
        'Salesforce': {
            'industry': 'Enterprise Software & CRM',
            'company_size': '79,000+ employees globally',
            'india_offices': 'Hyderabad, Bangalore, Mumbai',
            'interview_rounds': '3-4 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Object-Oriented Design'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 30, 'Medium': 50, 'Hard': 20},
            'interview_tips': 'Focus on data structures, algorithms, and object-oriented design. Salesforce new grad interviews emphasize coding problems and clean architecture. Strong emphasis on customer success. No system design.',
            'salary_range': '₹22L - ₹38L+ (New Grad)',
            'work_culture': 'Customer-focused, innovative, emphasis on social impact and equality. Excellent benefits and work environment.',
            'notable_products': ['Sales Cloud', 'Service Cloud', 'Marketing Cloud', 'Lightning Platform', 'Einstein AI'],
            'tech_stack': ['Apex', 'JavaScript', 'Java', 'Python', 'Lightning', 'Heroku', 'MuleSoft'],
            'india_specific': 'Salesforce India focuses on enterprise software development and customer success for Indian businesses.'
        },
        'Uber': {
            'industry': 'Transportation & Technology',
            'company_size': '32,000+ employees globally',
            'india_offices': 'Bangalore, Hyderabad, Mumbai',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Optimization'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 25, 'Medium': 50, 'Hard': 25},
            'interview_tips': 'Focus on data structures, algorithms, and optimization. Uber new grad interviews emphasize coding problems and efficiency. Strong emphasis on solving real-world problems. No system design.',
            'salary_range': '₹25L - ₹42L+ (New Grad)',
            'work_culture': 'Fast-paced, innovative, emphasis on solving real-world transportation problems. Great opportunities for impact.',
            'notable_products': ['Uber Ride', 'Uber Eats', 'Uber Freight', 'Uber for Business'],
            'tech_stack': ['Python', 'Java', 'Go', 'React', 'PostgreSQL', 'Redis', 'Kafka'],
            'india_specific': 'Uber India focuses on mobility solutions, food delivery, and transportation optimization for Indian cities.'
        },
        'Airbnb': {
            'industry': 'Travel & Hospitality Technology',
            'company_size': '6,800+ employees globally',
            'india_offices': 'Bangalore, Gurgaon',
            'interview_rounds': '5-7 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Clean Code'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 30, 'Medium': 50, 'Hard': 20},
            'interview_tips': 'Focus on data structures, algorithms, and clean code. Airbnb new grad interviews emphasize problem-solving and user experience. Strong emphasis on community and trust. No system design.',
            'salary_range': '₹28L - ₹45L+ (New Grad)',
            'work_culture': 'Community-focused, innovative, emphasis on belonging and trust. Excellent work environment.',
            'notable_products': ['Airbnb Platform', 'Experiences', 'Airbnb Plus', 'Airbnb for Work'],
            'tech_stack': ['React', 'Ruby on Rails', 'Python', 'PostgreSQL', 'Redis', 'AWS'],
            'india_specific': 'Airbnb India focuses on local travel experiences and accommodation solutions for Indian travelers.'
        },
        'Twitter': {
            'industry': 'Technology & Social Media',
            'company_size': '7,500+ employees globally',
            'india_offices': 'Bangalore, Mumbai',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Performance'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 25, 'Medium': 50, 'Hard': 25},
            'interview_tips': 'Focus on data structures, algorithms, and performance. Twitter new grad interviews emphasize coding problems and efficiency. Strong emphasis on global impact. No system design.',
            'salary_range': '₹25L - ₹40L+ (New Grad)',
            'work_culture': 'Fast-paced, innovative, emphasis on real-time communication and global impact. Great opportunities for innovation.',
            'notable_products': ['Twitter Platform', 'Periscope', 'Twitter Spaces', 'Twitter Blue'],
            'tech_stack': ['Scala', 'Java', 'Python', 'React', 'MySQL', 'Redis', 'Kafka'],
            'india_specific': 'Twitter India focuses on local content moderation, real-time systems, and platform optimization for Indian users.'
        },
        'LinkedIn': {
            'industry': 'Technology & Professional Networking',
            'company_size': '21,000+ employees globally',
            'india_offices': 'Bangalore, Mumbai',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Clean Code'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 30, 'Medium': 50, 'Hard': 20},
            'interview_tips': 'Focus on data structures, algorithms, and clean code. LinkedIn new grad interviews emphasize problem-solving and professional growth. Strong emphasis on data-driven insights. No system design.',
            'salary_range': '₹22L - ₹38L+ (New Grad)',
            'work_culture': 'Professional, growth-oriented, emphasis on career development and networking. Excellent work environment.',
            'notable_products': ['LinkedIn Platform', 'LinkedIn Learning', 'Sales Navigator', 'Recruiter'],
            'tech_stack': ['Java', 'Scala', 'Python', 'React', 'Kafka', 'Hadoop', 'Spark'],
            'india_specific': 'LinkedIn India focuses on professional networking, learning, and recruitment solutions for Indian professionals.'
        },
        'Palantir': {
            'industry': 'Technology & Data Analytics',
            'company_size': '3,800+ employees globally',
            'india_offices': 'Bangalore',
            'interview_rounds': '4-6 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Optimization'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Bit Manipulation'],
            'difficulty_distribution': {'Easy': 20, 'Medium': 45, 'Hard': 35},
            'interview_tips': 'Focus on data structures, algorithms, and optimization. Palantir new grad interviews emphasize complex problem-solving and efficiency. Strong emphasis on mission-driven work. No system design.',
            'salary_range': '₹30L - ₹55L+ (New Grad)',
            'work_culture': 'Mission-driven, innovative, emphasis on solving complex data problems. Excellent opportunities for challenging work.',
            'notable_products': ['Palantir Gotham', 'Palantir Foundry', 'Palantir Apollo'],
            'tech_stack': ['Java', 'Python', 'TypeScript', 'PostgreSQL', 'Spark', 'Kubernetes'],
            'india_specific': 'Palantir India focuses on data analytics and enterprise software development for Indian government and businesses.'
        },
        'Stripe': {
            'industry': 'Financial Technology',
            'company_size': '8,000+ employees globally',
            'india_offices': 'Bangalore',
            'interview_rounds': '4-5 rounds',
            'technical_focus': ['Data Structures', 'Algorithms', 'Problem Solving', 'Clean Code'],
            'common_topics': ['Arrays', 'Strings', 'Trees', 'Graphs', 'Dynamic Programming', 'Hash Tables'],
            'difficulty_distribution': {'Easy': 25, 'Medium': 50, 'Hard': 25},
            'interview_tips': 'Focus on data structures, algorithms, and clean code. Stripe new grad interviews emphasize problem-solving and developer experience. Strong emphasis on reliability. No system design.',
            'salary_range': '₹30L - ₹55L+ (New Grad)',
            'work_culture': 'Developer-focused, innovative, emphasis on building tools for developers. Excellent work environment.',
            'notable_products': ['Stripe Payments', 'Stripe Connect', 'Stripe Atlas', 'Stripe Terminal'],
            'tech_stack': ['Ruby', 'Python', 'JavaScript', 'Go', 'PostgreSQL', 'Redis', 'Kafka'],
            'india_specific': 'Stripe India focuses on payment processing and financial technology solutions for Indian businesses.'
        }
    }
    return company_insights

def main():
    # Header
    st.markdown('<h1 class="main-header">💼 Interview Question Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("### Discover, Analyze, and Prepare for Technical Interviews")
    
    # Load data
    df = load_data()
    
    # Sidebar
    st.sidebar.title("🔍 Filters")
    
    # Company filter
    companies = ['All'] + sorted(df['company'].unique().tolist())
    selected_company = st.sidebar.selectbox("Select Company", companies)
    
    # Category filter
    categories = ['All'] + sorted(df['category'].unique().tolist())
    selected_category = st.sidebar.selectbox("Select Category", categories)
    
    # Difficulty filter
    difficulties = ['All'] + sorted(df['difficulty'].unique().tolist())
    selected_difficulty = st.sidebar.selectbox("Select Difficulty", difficulties)
    
    # Source filter
    sources = ['All'] + sorted(df['source'].unique().tolist())
    selected_source = st.sidebar.selectbox("Select Source", sources)
    
    # Apply filters
    filtered_df = df.copy()
    
    if selected_company != 'All':
        filtered_df = filtered_df[filtered_df['company'] == selected_company]
    
    if selected_category != 'All':
        filtered_df = filtered_df[filtered_df['category'] == selected_category]
    
    if selected_difficulty != 'All':
        filtered_df = filtered_df[filtered_df['difficulty'] == selected_difficulty]
    
    if selected_source != 'All':
        filtered_df = filtered_df[filtered_df['source'] == selected_source]
    
    # Main content
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Questions", len(filtered_df))
    
    with col2:
        st.metric("Companies Covered", len(filtered_df['company'].unique()))
    
    with col3:
        st.metric("Categories", len(filtered_df['category'].unique()))
    
    with col4:
        st.metric("Latest Update", filtered_df['date_scraped'].iloc[0] if len(filtered_df) > 0 else "N/A")
    
    # Charts section
    st.markdown("---")
    st.markdown("## 📊 Analytics & Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Questions by Company
        if len(filtered_df) > 0:
            company_counts = filtered_df['company'].value_counts().head(10)
            fig_company = px.bar(
                x=company_counts.values,
                y=company_counts.index,
                orientation='h',
                title="Questions by Company (Top 10)",
                labels={'x': 'Number of Questions', 'y': 'Company'}
            )
            st.plotly_chart(fig_company, use_container_width=True)
        
        # Questions by Category
        if len(filtered_df) > 0:
            category_counts = filtered_df['category'].value_counts()
            fig_category = px.pie(
                values=category_counts.values,
                names=category_counts.index,
                title="Questions by Category"
            )
            st.plotly_chart(fig_category, use_container_width=True)
    
    with col2:
        # Questions by Difficulty
        if len(filtered_df) > 0:
            difficulty_counts = filtered_df['difficulty'].value_counts()
            fig_difficulty = px.bar(
                x=difficulty_counts.index,
                y=difficulty_counts.values,
                title="Questions by Difficulty",
                color=difficulty_counts.index,
                color_discrete_map={'Easy': '#28a745', 'Medium': '#ffc107', 'Hard': '#dc3545'}
            )
            st.plotly_chart(fig_difficulty, use_container_width=True)
        
        # Questions by Source
        if len(filtered_df) > 0:
            source_counts = filtered_df['source'].value_counts()
            fig_source = px.pie(
                values=source_counts.values,
                names=source_counts.index,
                title="Questions by Source"
            )
            st.plotly_chart(fig_source, use_container_width=True)
    
    # Company Insights
    st.markdown("---")
    st.markdown("## 🏢 Company Insights")
    
    # Get comprehensive company insights
    company_insights_data = get_company_insights_data()
    
    # Add company comparison section
    st.markdown("### 📊 Company Comparison")
    
    # Create comparison metrics
    comparison_data = []
    for company in filtered_df['company'].unique():
        company_data = filtered_df[filtered_df['company'] == company]
        company_info = company_insights_data.get(company, {})
        
        comparison_data.append({
            'Company': company,
            'Total Questions': len(company_data),
            'Industry': company_info.get('industry', 'Technology'),
            'India Offices': company_info.get('india_offices', 'N/A'),
            'Interview Rounds': company_info.get('interview_rounds', 'N/A'),
            'Salary Range': company_info.get('salary_range', 'N/A')
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    
    # Display comparison table
    if len(comparison_df) > 0:
        st.dataframe(comparison_df, use_container_width=True)
    
    # Company size vs questions visualization
    if len(comparison_df) > 1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Industry distribution
            industry_counts = comparison_df['Industry'].value_counts()
            fig_industry = px.pie(
                values=industry_counts.values,
                names=industry_counts.index,
                title="Companies by Industry"
            )
            st.plotly_chart(fig_industry, use_container_width=True)
        
        with col2:
            # India offices distribution
            office_counts = comparison_df['India Offices'].value_counts().head(10)
            fig_offices = px.bar(
                x=office_counts.values,
                y=office_counts.index,
                orientation='h',
                title="Top Indian Office Locations",
                labels={'x': 'Number of Companies', 'y': 'City'}
            )
            st.plotly_chart(fig_offices, use_container_width=True)
    
    # Create company insights cards
    company_insights = []
    for company in filtered_df['company'].unique():
        company_data = filtered_df[filtered_df['company'] == company]
        
        # Calculate insights from existing data
        total_questions = len(company_data)
        top_category = company_data['category'].mode().iloc[0] if len(company_data) > 0 else 'N/A'
        difficulty_dist = company_data['difficulty'].value_counts()
        
        # Create distribution string
        dist_str = ""
        for diff, count in difficulty_dist.items():
            percentage = (count / total_questions) * 100
            dist_str += f"{diff}: {percentage:.1f}% "
        
        # Get additional company data
        company_info = company_insights_data.get(company, {})
        
        company_insights.append({
            'company': company,
            'total_questions': total_questions,
            'top_category': top_category,
            'difficulty_distribution': dist_str,
            'industry': company_info.get('industry', 'Technology'),
            'company_size': company_info.get('company_size', 'N/A'),
            'interview_rounds': company_info.get('interview_rounds', 'N/A'),
            'technical_focus': company_info.get('technical_focus', []),
            'common_topics': company_info.get('common_topics', []),
            'interview_tips': company_info.get('interview_tips', 'N/A'),
            'salary_range': company_info.get('salary_range', 'N/A'),
            'work_culture': company_info.get('work_culture', 'N/A'),
            'notable_products': company_info.get('notable_products', []),
            'tech_stack': company_info.get('tech_stack', []),
            'india_offices': company_info.get('india_offices', 'N/A'),
            'india_specific': company_info.get('india_specific', 'N/A')
        })
    
    # Display company insights
    insights_df = pd.DataFrame(company_insights)
    insights_df = insights_df.sort_values('total_questions', ascending=False)
    
    st.markdown("### 🎯 Detailed Company Insights (New Grad Focus)")
    
    for _, row in insights_df.head(10).iterrows():
        with st.expander(f"🏢 {row['company']} - {row['total_questions']} questions"):
            # Company Overview
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("**📊 Company Overview**")
                st.write(f"**Industry:** {row['industry']}")
                st.write(f"**Global Size:** {row['company_size']}")
                st.write(f"**India Offices:** {row['india_offices']}")
            
            with col2:
                st.markdown("**🎯 New Grad Focus**")
                st.write(f"**Rounds:** {row['interview_rounds']}")
                st.write(f"**Salary Range:** {row['salary_range']}")
                st.write(f"**Work Culture:** {row['work_culture']}")
                st.write(f"**Top Category:** {row['top_category']}")
                st.write(f"**Difficulty Distribution:** {row['difficulty_distribution']}")
            
            with col3:
                st.markdown("**💡 New Grad Interview Tips**")
                st.write(row['interview_tips'])
            
            # Technical Details
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**🔧 New Grad Technical Focus**")
                if row['technical_focus']:
                    for focus in row['technical_focus']:
                        st.write(f"• {focus}")
                else:
                    st.write("N/A")
                
                st.markdown("**📚 Common New Grad Topics**")
                if row['common_topics']:
                    for topic in row['common_topics']:
                        st.write(f"• {topic}")
                else:
                    st.write("N/A")
                
                st.markdown("**🇮🇳 India-Specific Focus**")
                if row['india_specific']:
                    st.write(row['india_specific'])
                else:
                    st.write("N/A")
            
            with col2:
                st.markdown("**🚀 Notable Products**")
                if row['notable_products']:
                    for product in row['notable_products']:
                        st.write(f"• {product}")
                else:
                    st.write("N/A")
                
                st.markdown("**⚙️ Tech Stack**")
                if row['tech_stack']:
                    for tech in row['tech_stack']:
                        st.write(f"• {tech}")
                else:
                    st.write("N/A")
    
    # Questions List
    st.markdown("---")
    st.markdown("## 📝 Interview Questions")
    
    # Search functionality
    search_term = st.text_input("🔍 Search questions...", placeholder="Enter keywords to search")
    
    if search_term:
        search_filtered = filtered_df[
            filtered_df['question'].str.contains(search_term, case=False, na=False)
        ]
    else:
        search_filtered = filtered_df
    
    # Display questions with clickable links
    for idx, row in search_filtered.iterrows():
        with st.expander(f"💡 {row['question'][:100]}..."):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write(f"**Company:** {row['company']}")
                st.write(f"**Category:** {row['category']}")
            
            with col2:
                st.write(f"**Difficulty:** {row['difficulty']}")
                st.write(f"**Source:** {row['source']}")
            
            with col3:
                st.write(f"**Round Type:** {row['round_type']}")
                st.write(f"**Date Scraped:** {row['date_scraped']}")
            
            st.write(f"**Full Question:** {row['question']}")
            
            # Add clickable link to the question
            if pd.notna(row['url']) and row['url'] != 'https://example.com':
                st.markdown(f"""
                <div style="margin-top: 10px;">
                    <a href="{row['url']}" target="_blank" class="question-link">
                        🔗 View Question on {row['source']}
                    </a>
                </div>
                """, unsafe_allow_html=True)
                
                # Also add a button for better UX
                if st.button(f"Open in {row['source']}", key=f"btn_{idx}"):
                    st.markdown(f"[Click here to open the question]({row['url']})")
            else:
                st.info("📝 This is a sample question. Real questions will have clickable links to their sources.")
    
    # Scraping section
    st.markdown("---")
    st.markdown("## 🔄 Update Data")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Refresh Sample Data"):
            with st.spinner("Generating new sample data..."):
                new_data = generate_sample_data()
                new_df = pd.DataFrame(new_data)
                new_df.to_csv('sample_interview_questions.csv', index=False)
                st.success("Data refreshed successfully!")
                st.rerun()
    
    with col2:
        if st.button("📥 Download Data"):
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"interview_questions_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>💡 Built for AlgoUniversity Hackathon | TSE Role Assessment</p>
        <p>🔧 Technologies: Python, Streamlit, Plotly, Web Scraping</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main() 