# 💼 Interview Question Dashboard

A comprehensive web application for curating, analyzing, and preparing for technical interview questions from top tech companies. Built specifically for new graduates and interns with a focus on the Indian market.

## 🎯 Project Overview

This dashboard is designed to help students and new graduates prepare for technical interviews by providing:

- **Question Curation**: Browse and filter interview questions by company, category, and difficulty
- **Company Insights**: Detailed information about interview processes for new grads
- **Analytics**: Visual insights into question distribution and trends
- **Indian Market Focus**: Salary ranges, office locations, and market-specific information

## ✨ Key Features

### 📊 Analytics Dashboard
- **Real-time Metrics**: Total questions, companies covered, categories, latest updates
- **Interactive Charts**: 
  - Questions by company (top 10)
  - Questions by category (pie chart)
  - Questions by difficulty (bar chart)
  - Questions by source (pie chart)

### 🏢 Company Insights
- **New Grad Focus**: Interview formats specifically for college graduates
- **Technical Focus Areas**: Data structures, algorithms, problem solving
- **Common Topics**: Arrays, Strings, Trees, Graphs, Dynamic Programming
- **Interview Tips**: Company-specific preparation advice
- **Salary Information**: Indian market salary ranges in rupees
- **Office Locations**: Indian office locations for each company

### 🔍 Advanced Filtering
- **Company Filter**: Select specific companies or view all
- **Category Filter**: Filter by question categories (Arrays, Strings, etc.)
- **Difficulty Filter**: Easy, Medium, Hard questions
- **Source Filter**: LeetCode, Glassdoor, GeeksforGeeks, etc.
- **Search Functionality**: Keyword-based question search

### 📝 Question Management
- **Detailed Question View**: Full question text with metadata
- **Clickable Links**: Direct links to question sources
- **Download Data**: Export filtered questions as CSV
- **Data Refresh**: Generate new sample data

## 🚀 Technologies Used

### Frontend
- **Streamlit**: Web application framework
- **Plotly**: Interactive data visualization
- **Custom CSS**: Styled components and responsive design

### Backend
- **Python**: Core programming language
- **Pandas**: Data manipulation and analysis
- **BeautifulSoup**: Web scraping capabilities
- **Requests**: HTTP library for web scraping

### Data Sources
- **LeetCode**: Coding problems and solutions
- **Glassdoor**: Company interview questions
- **GeeksforGeeks**: Technical interview resources
- **HackerRank**: Programming challenges
- **Reddit**: Community-sourced questions

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Algohackathon
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run dashboard.py
   ```

4. **Access the dashboard**
   - Open your browser and go to `http://localhost:8501`
   - The dashboard will load with sample data

## 📋 Requirements

Create a `requirements.txt` file with the following dependencies:

```txt
streamlit>=1.28.0
pandas>=1.5.0
plotly>=5.15.0
requests>=2.28.0
beautifulsoup4>=4.11.0
numpy>=1.24.0
```

## 🎮 Usage Guide

### Getting Started
1. **Launch the Dashboard**: Run `streamlit run dashboard.py`
2. **Explore Metrics**: View the main metrics at the top of the page
3. **Use Filters**: Use the sidebar to filter questions by company, category, difficulty, or source
4. **View Analytics**: Explore the interactive charts and visualizations
5. **Browse Questions**: Click on question expanders to view full details

### Company Insights
1. **Company Comparison**: View the comparison table for quick insights
2. **Detailed Insights**: Click on company expanders for comprehensive information
3. **New Grad Focus**: Pay attention to the "New Grad Interview Format" section
4. **Technical Focus**: Review the technical focus areas and common topics

### Question Management
1. **Search Questions**: Use the search bar to find specific questions
2. **Filter Questions**: Apply multiple filters to narrow down results
3. **Download Data**: Export filtered questions as CSV for offline use
4. **Refresh Data**: Generate new sample data when needed

## 🏗️ Project Structure

```
Algohackathon/
├── dashboard.py              # Main Streamlit application
├── scraper_simple.py         # Web scraping and data generation
├── sample_interview_questions.csv  # Sample data file
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
└── Intern Task _ AlgoUniversity.xlsx  # Original task document
```

## 🔧 Key Components

### Dashboard (`dashboard.py`)
- **Main Application**: Streamlit web interface
- **Data Loading**: Cached data loading with fallback to sample data
- **Company Insights**: Comprehensive company information for new grads
- **Visualizations**: Interactive charts using Plotly
- **Filtering System**: Multi-criteria filtering and search

### Scraper (`scraper_simple.py`)
- **Sample Data Generation**: Creates realistic interview questions
- **Question Categorization**: Automatic categorization based on keywords
- **Difficulty Assessment**: AI-powered difficulty classification
- **URL Generation**: Realistic URLs for different sources

## 🎯 Target Companies

The dashboard covers 20+ top tech companies including:

- **FAANG**: Google, Apple, Amazon, Meta, Netflix
- **Tech Giants**: Microsoft, Adobe, Salesforce
- **Startups**: Uber, Airbnb, Stripe, DoorDash
- **FinTech**: Coinbase, Robinhood, Square
- **Communication**: Zoom, Slack, Twitter

## 🇮🇳 Indian Market Focus

### Salary Information
- **New Grad Salaries**: ₹15L - ₹55L+ per annum
- **Company-specific Ranges**: Detailed salary information for each company
- **Market Trends**: Indian tech market insights

### Office Locations
- **Major Hubs**: Bangalore, Hyderabad, Mumbai, Delhi, Pune
- **Company Offices**: Specific office locations for each company
- **Regional Focus**: India-specific operations and focus areas

## 📈 Data Categories

### Question Categories
- **Data Structures**: Arrays, Strings, Linked Lists, Trees, Graphs
- **Algorithms**: Sorting, Searching, Dynamic Programming, Greedy
- **Problem Solving**: Clean Code, Optimization, Edge Cases
- **System Design**: Architecture, Scalability, Distributed Systems

### Difficulty Levels
- **Easy**: Basic problems, fundamental concepts
- **Medium**: Standard interview questions, moderate complexity
- **Hard**: Advanced problems, optimization challenges

## 🔄 Data Management

### Sample Data
- **50+ Sample Questions**: Realistic interview questions
- **Multiple Sources**: LeetCode, Glassdoor, GeeksforGeeks, etc.
- **Realistic URLs**: Properly formatted source links
- **Metadata**: Company, category, difficulty, date information

### Data Refresh
- **Generate New Data**: Create fresh sample questions
- **CSV Export**: Download filtered data for offline use
- **Caching**: Efficient data loading and caching

## 🎨 UI/UX Features

### Responsive Design
- **Wide Layout**: Optimized for desktop viewing
- **Sidebar Navigation**: Easy access to filters
- **Expandable Sections**: Clean, organized information display
- **Interactive Elements**: Clickable links and buttons

### Visual Elements
- **Custom CSS**: Professional styling and branding
- **Color-coded Difficulty**: Easy (green), Medium (yellow), Hard (red)
- **Company Icons**: Visual company identification
- **Progress Indicators**: Loading states and feedback

## 🚀 Future Enhancements

### Planned Features
- **Real-time Scraping**: Live data from interview platforms
- **User Accounts**: Personalized question collections
- **Progress Tracking**: Interview preparation progress
- **Mock Interviews**: Simulated interview sessions
- **Mobile App**: Native mobile application

### Technical Improvements
- **Database Integration**: PostgreSQL/MongoDB for data storage
- **API Development**: RESTful API for data access
- **Authentication**: User login and authorization
- **Real-time Updates**: Live data synchronization

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Code Standards
- **Python PEP 8**: Follow Python style guidelines
- **Documentation**: Add comments and docstrings
- **Testing**: Include unit tests for new features
- **Error Handling**: Proper exception handling

## 📄 License

This project is built for the AlgoUniversity Hackathon and TSE Role Assessment.

## 👥 Team

- **Project**: Interview Question Dashboard
- **Purpose**: AlgoUniversity Hackathon Submission
- **Role**: TSE (Technical Support Engineer) Assessment
- **Focus**: New Grad Interview Preparation

## 📞 Support

For questions or support:
- **Project**: AlgoUniversity Hackathon
- **Documentation**: This README file
- **Issues**: Create GitHub issues for bugs or feature requests

---

**Built with ❤️ for the AlgoUniversity Hackathon | TSE Role Assessment** 