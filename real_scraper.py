import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
from fake_useragent import UserAgent
import re
from datetime import datetime, timedelta
import json
import os

class RealInterviewScraper:
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        })
        
        # Target companies from the Excel file
        self.companies = [
            'Google', 'Microsoft', 'Amazon', 'Apple', 'Meta', 'Netflix', 'Adobe',
            'Salesforce', 'Uber', 'Airbnb', 'Twitter', 'LinkedIn', 'Palantir',
            'Stripe', 'Square', 'Coinbase', 'Robinhood', 'DoorDash', 'Instacart',
            'Zoom', 'Slack', 'Atlassian', 'Shopify', 'Twilio', 'Datadog',
            'Snowflake', 'MongoDB', 'Elastic', 'GitHub', 'GitLab', 'Docker',
            'Kubernetes', 'HashiCorp', 'Vercel', 'Netlify', 'ByteDance', 'TikTok',
            'NVIDIA', 'Intel', 'AMD', 'Qualcomm', 'Texas Instruments', 'IBM',
            'Oracle', 'SAP', 'VMware', 'Cisco', 'Juniper', 'F5 Networks'
        ]
        
    def scrape_leetcode_company_questions(self, company_name):
        """Scrape questions from LeetCode company tags"""
        questions = []
        try:
            # LeetCode company page URL pattern
            company_slug = company_name.lower().replace(' ', '-').replace('&', 'and')
            url = f"https://leetcode.com/company/{company_slug}/"
            
            response = self.session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Look for question elements
                question_elements = soup.find_all(['div', 'span'], class_=re.compile(r'question|problem|title'))
                
                for element in question_elements:
                    question_text = element.get_text(strip=True)
                    if question_text and len(question_text) > 10:
                        # Extract question number and title
                        match = re.search(r'(\d+)\.\s*(.+)', question_text)
                        if match:
                            question_num, question_title = match.groups()
                            questions.append({
                                'question': f"LeetCode #{question_num}: {question_title}",
                                'source': 'LeetCode',
                                'company': company_name,
                                'category': self.categorize_question(question_title),
                                'difficulty': self.assess_difficulty(question_title),
                                'round_type': 'Technical Interview',
                                'date_scraped': datetime.now().strftime('%Y-%m-%d'),
                                'url': url
                            })
                        
        except Exception as e:
            print(f"Error scraping LeetCode for {company_name}: {str(e)}")
            
        return questions
    
    def scrape_glassdoor_interviews(self, company_name):
        """Scrape interview questions from Glassdoor"""
        questions = []
        try:
            # Glassdoor interview questions URL
            company_slug = company_name.lower().replace(' ', '-').replace('&', 'and')
            url = f"https://www.glassdoor.com/Interview/{company_slug}-interview-questions-SRCH_IL.0,{len(company_name)}.htm"
            
            response = self.session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Look for interview question elements
                question_elements = soup.find_all(['div', 'p'], class_=re.compile(r'interview|question|review'))
                
                for element in question_elements:
                    question_text = element.get_text(strip=True)
                    if question_text and len(question_text) > 20 and '?' in question_text:
                        questions.append({
                            'question': question_text,
                            'source': 'Glassdoor',
                            'company': company_name,
                            'category': self.categorize_question(question_text),
                            'difficulty': self.assess_difficulty(question_text),
                            'round_type': 'Technical Interview',
                            'date_scraped': datetime.now().strftime('%Y-%m-%d'),
                            'url': url
                        })
                        
        except Exception as e:
            print(f"Error scraping Glassdoor for {company_name}: {str(e)}")
            
        return questions
    
    def scrape_geeksforgeeks_company(self, company_name):
        """Scrape questions from GeeksforGeeks company pages"""
        questions = []
        try:
            # GeeksforGeeks company page
            company_slug = company_name.lower().replace(' ', '-').replace('&', 'and')
            url = f"https://www.geeksforgeeks.org/tag/{company_slug}/"
            
            response = self.session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Look for problem links
                problem_links = soup.find_all('a', href=re.compile(r'/problems/'))
                
                for link in problem_links[:10]:  # Limit to 10 problems
                    problem_title = link.get_text(strip=True)
                    if problem_title and len(problem_title) > 5:
                        questions.append({
                            'question': f"GeeksforGeeks: {problem_title}",
                            'source': 'GeeksforGeeks',
                            'company': company_name,
                            'category': self.categorize_question(problem_title),
                            'difficulty': self.assess_difficulty(problem_title),
                            'round_type': 'Technical Interview',
                            'date_scraped': datetime.now().strftime('%Y-%m-%d'),
                            'url': f"https://www.geeksforgeeks.org{link.get('href')}"
                        })
                        
        except Exception as e:
            print(f"Error scraping GeeksforGeeks for {company_name}: {str(e)}")
            
        return questions
    
    def scrape_hackerrank_company(self, company_name):
        """Scrape questions from HackerRank company pages"""
        questions = []
        try:
            # HackerRank company page
            company_slug = company_name.lower().replace(' ', '-').replace('&', 'and')
            url = f"https://www.hackerrank.com/companies/{company_slug}/challenges"
            
            response = self.session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Look for challenge links
                challenge_links = soup.find_all('a', href=re.compile(r'/challenges/'))
                
                for link in challenge_links[:10]:  # Limit to 10 challenges
                    challenge_title = link.get_text(strip=True)
                    if challenge_title and len(challenge_title) > 5:
                        questions.append({
                            'question': f"HackerRank: {challenge_title}",
                            'source': 'HackerRank',
                            'company': company_name,
                            'category': self.categorize_question(challenge_title),
                            'difficulty': self.assess_difficulty(challenge_title),
                            'round_type': 'Technical Interview',
                            'date_scraped': datetime.now().strftime('%Y-%m-%d'),
                            'url': f"https://www.hackerrank.com{link.get('href')}"
                        })
                        
        except Exception as e:
            print(f"Error scraping HackerRank for {company_name}: {str(e)}")
            
        return questions
    
    def scrape_github_interview_prep(self, company_name):
        """Scrape questions from GitHub interview prep repositories"""
        questions = []
        try:
            # Search GitHub for interview prep repositories
            search_query = f"{company_name} interview questions"
            url = f"https://github.com/search?q={search_query}&type=repositories"
            
            response = self.session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Look for repository links
                repo_links = soup.find_all('a', href=re.compile(r'/[^/]+/[^/]+$'))
                
                for link in repo_links[:3]:  # Check top 3 repositories
                    repo_url = f"https://github.com{link.get('href')}"
                    repo_name = link.get_text(strip=True)
                    
                    # Try to get README content
                    readme_url = f"{repo_url}/blob/main/README.md"
                    readme_response = self.session.get(readme_url, timeout=15)
                    
                    if readme_response.status_code == 200:
                        readme_soup = BeautifulSoup(readme_response.content, 'html.parser')
                        readme_text = readme_soup.get_text()
                        
                        # Extract questions from README
                        extracted_questions = self.extract_questions_from_text(readme_text)
                        
                        for question in extracted_questions[:5]:  # Limit to 5 questions per repo
                            questions.append({
                                'question': question,
                                'source': f'GitHub - {repo_name}',
                                'company': company_name,
                                'category': self.categorize_question(question),
                                'difficulty': self.assess_difficulty(question),
                                'round_type': 'Technical Interview',
                                'date_scraped': datetime.now().strftime('%Y-%m-%d'),
                                'url': repo_url
                            })
                        
        except Exception as e:
            print(f"Error scraping GitHub for {company_name}: {str(e)}")
            
        return questions
    
    def extract_questions_from_text(self, text):
        """Extract questions from text content"""
        questions = []
        
        # Split by common question patterns
        question_patterns = [
            r'[^.!?]*\?[^.!?]*',
            r'[^.!?]*asked[^.!?]*[.!?]',
            r'[^.!?]*question[^.!?]*[.!?]',
            r'[^.!?]*problem[^.!?]*[.!?]',
            r'[^.!?]*challenge[^.!?]*[.!?]',
            r'[^.!?]*implement[^.!?]*[.!?]',
            r'[^.!?]*design[^.!?]*[.!?]',
            r'[^.!?]*algorithm[^.!?]*[.!?]'
        ]
        
        for pattern in question_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                clean_match = re.sub(r'\s+', ' ', match.strip())
                if len(clean_match) > 15 and len(clean_match) < 500:
                    questions.append(clean_match)
        
        return list(set(questions))  # Remove duplicates
    
    def categorize_question(self, question_text):
        """Categorize question based on keywords"""
        question_lower = question_text.lower()
        
        category_keywords = {
            'Arrays': ['array', 'subarray', 'sum', 'maximum', 'minimum', 'sort', 'search'],
            'Strings': ['string', 'palindrome', 'anagram', 'substring', 'concatenate'],
            'Linked Lists': ['linked list', 'node', 'pointer', 'reverse'],
            'Trees': ['tree', 'binary tree', 'node', 'traversal', 'bst'],
            'Graphs': ['graph', 'node', 'edge', 'path', 'traversal', 'dfs', 'bfs'],
            'Dynamic Programming': ['dp', 'dynamic programming', 'memoization', 'optimization'],
            'System Design': ['system design', 'architecture', 'scalable', 'distributed', 'microservices'],
            'Object-Oriented Design': ['class', 'object', 'inheritance', 'polymorphism', 'design pattern'],
            'Machine Learning': ['ml', 'machine learning', 'model', 'algorithm', 'neural network'],
            'Database Design': ['database', 'sql', 'nosql', 'schema', 'index'],
            'Bit Manipulation': ['bit', 'xor', 'and', 'or', 'shift'],
            'Math': ['math', 'prime', 'factorial', 'gcd', 'lcm'],
            'Sorting': ['sort', 'quicksort', 'mergesort', 'bubble sort'],
            'Searching': ['search', 'binary search', 'linear search']
        }
        
        for category, keywords in category_keywords.items():
            if any(keyword in question_lower for keyword in keywords):
                return category
        
        return 'General'
    
    def assess_difficulty(self, question_text):
        """Assess question difficulty based on keywords and length"""
        question_lower = question_text.lower()
        
        # Easy indicators
        easy_keywords = ['basic', 'simple', 'easy', 'fundamental', 'print', 'sum']
        if any(keyword in question_lower for keyword in easy_keywords):
            return 'Easy'
        
        # Hard indicators
        hard_keywords = ['complex', 'advanced', 'optimization', 'efficient', 'algorithm', 'design', 'system']
        if any(keyword in question_lower for keyword in hard_keywords):
            return 'Hard'
        
        # Medium by default
        return 'Medium'
    
    def scrape_all_companies(self, limit=10):
        """Scrape questions for all companies"""
        all_questions = []
        
        for i, company in enumerate(self.companies[:limit]):
            print(f"Scraping {company}... ({i+1}/{min(limit, len(self.companies))})")
            
            # Scrape from multiple sources
            sources = [
                self.scrape_leetcode_company_questions,
                self.scrape_glassdoor_interviews,
                self.scrape_geeksforgeeks_company,
                self.scrape_hackerrank_company,
                self.scrape_github_interview_prep
            ]
            
            for source_func in sources:
                try:
                    questions = source_func(company)
                    all_questions.extend(questions)
                    print(f"  - {source_func.__name__}: {len(questions)} questions")
                except Exception as e:
                    print(f"  - {source_func.__name__}: Error - {str(e)}")
                
                # Add delay to be respectful
                time.sleep(random.uniform(2, 5))
            
            print(f"  Total for {company}: {len([q for q in all_questions if q['company'] == company])} questions")
            print("-" * 50)
        
        return all_questions
    
    def save_to_csv(self, questions, filename='real_interview_questions.csv'):
        """Save questions to CSV file"""
        if questions:
            df = pd.DataFrame(questions)
            df.to_csv(filename, index=False)
            print(f"Saved {len(questions)} questions to {filename}")
            return df
        else:
            print("No questions to save")
            return None

def main():
    """Main function to run the scraper"""
    scraper = RealInterviewScraper()
    
    print("🚀 Starting Interview Question Scraper")
    print("=" * 50)
    
    # Scrape questions for top companies
    questions = scraper.scrape_all_companies(limit=5)  # Start with 5 companies
    
    if questions:
        # Save to CSV
        df = scraper.save_to_csv(questions)
        
        # Print summary
        print("\n📊 Scraping Summary:")
        print(f"Total Questions: {len(questions)}")
        print(f"Companies Covered: {len(df['company'].unique())}")
        print(f"Sources Used: {len(df['source'].unique())}")
        print(f"Categories Found: {len(df['category'].unique())}")
        
        # Show sample questions
        print("\n📝 Sample Questions:")
        for i, question in enumerate(questions[:5]):
            print(f"{i+1}. {question['question'][:100]}...")
            print(f"   Company: {question['company']} | Category: {question['category']} | Difficulty: {question['difficulty']}")
            print()
    else:
        print("❌ No questions were scraped. Check your internet connection and try again.")

if __name__ == "__main__":
    main() 