# 🤖 AI-Powered SQL Query Assistant with Google Gemini

An intelligent Retrieval-Augmented Generation (RAG) system that transforms natural language questions into SQL queries and delivers human-readable answers — making databases accessible to everyone, regardless of technical expertise.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [API Configuration](#api-configuration)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## 🎯 Overview

This project implements a **RAG (Retrieval-Augmented Generation) pipeline** powered by **Google Gemini** that bridges the gap between natural language and database queries. Users can ask questions in plain English, and the system automatically generates SQL queries, executes them safely, and returns natural language answers.

### Why This Project?

- **Zero SQL Knowledge Required**: Non-technical users can query databases effortlessly
- **Real-Time Insights**: Instant data retrieval and analysis
- **Safe Execution**: Built-in error handling and SQL injection prevention
- **Context-Aware**: Understands database schema and relationships
- **Educational**: Learn SQL by seeing how questions translate to queries

## ✨ Features

- 🔮 **Natural Language to SQL**: Converts plain English to SQL queries using Gemini
- 🛡️ **Safe Query Execution**: Prevents SQL injection and validates queries
- 💬 **Natural Language Responses**: Converts query results back to readable answers
- 📊 **Multi-Database Support**: Works with various SQL databases
- 🎨 **Interactive UI**: Clean Streamlit interface
- 🔄 **Real-Time Processing**: Instant query generation and execution
- 📈 **Error Handling**: Graceful error messages and debugging support
- 🧠 **Context Retention**: Maintains conversation context for follow-up questions

## 🛠️ Tech Stack

**AI/ML:**
- Google Gemini API
- RAG Architecture
- Prompt Engineering

**Backend:**
- Python 3.8+
- SQL (SQLite/MySQL/PostgreSQL)
- Flask (optional)

**Frontend:**
- Streamlit

**Development:**
- VS Code
- Git
- Jupyter Notebook

**Libraries:**
- google-generativeai
- sqlalchemy
- pandas
- python-dotenv

## 🏗️ Architecture
```
User Question (Natural Language)
         ↓
    Gemini LLM
         ↓
   SQL Query Generation
         ↓
  Query Validation & Cleaning
         ↓
   Safe SQL Execution
         ↓
    Results Retrieval
         ↓
    Gemini LLM
         ↓
Natural Language Answer
```

### RAG Pipeline Flow

1. **Input Processing**: User submits natural language question
2. **Context Building**: System retrieves database schema and metadata
3. **Query Generation**: Gemini generates appropriate SQL query
4. **Query Validation**: System validates and sanitizes the query
5. **Execution**: Query runs safely against the database
6. **Result Processing**: Results are formatted and prepared
7. **Answer Generation**: Gemini converts results to natural language
8. **Output Display**: User receives human-readable answer

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- SQL Database (SQLite/MySQL/PostgreSQL)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/YourUsername/SQL-Query-Assistant.git
cd SQL-Query-Assistant
```

### Step 2: Create Virtual Environment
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

### Step 4: Set Up Environment Variables

Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
DATABASE_URL=sqlite:///database.db
# Or for MySQL/PostgreSQL
# DATABASE_URL=mysql://user:password@localhost/dbname
# DATABASE_URL=postgresql://user:password@localhost/dbname
```

### Step 5: Initialize Database
```bash
python src/setup_database.py
```

## 💻 Usage

### Running the Streamlit App
```bash
streamlit run sql.py
```

The application will open at `http://localhost:8501`

### Using the Application

1. **Ask a Question:**
   - Type your question in natural language
   - Example: "What are the top 5 products by sales?"

2. **View Results:**
   - See the generated SQL query
   - View the query results
   - Read the natural language answer

3. **Follow-up Questions:**
   - Ask related questions for deeper insights
   - System maintains context automatically

### Command Line Usage
```python
from src.rag_application import generate_sql_answer

# Ask a question
question = "How many customers do we have from California?"
answer = generate_sql_answer(question)
print(answer)
```

## 🔍 How It Works

### 1. Natural Language Processing
```python
user_input = "Show me total sales by region"
```

### 2. SQL Query Generation
```python
# Gemini generates:
SELECT region, SUM(sales_amount) as total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;
```

### 3. Safe Execution
```python
# System validates and executes query safely
results = execute_query(sql_query)
```

### 4. Natural Language Answer
```python
# Gemini converts results to:
"Based on the data, here are the total sales by region:
- North: $1,245,000
- South: $987,000
- East: $856,000
- West: $743,000"
```

## 📁 Project Structure
```
SQL-Query-Assistant/
│
├── data/
│   ├── database.db                # SQLite database
│   └── sample_data.sql            # Sample data for testing
│
├── src/
│   ├── __init__.py
│   ├── rag_application.py         # Main RAG logic
│   ├── sql_executor.py            # SQL execution module
│   ├── query_generator.py         # Query generation logic
│   ├── prompt_templates.py        # Gemini prompt templates
│   └── utils.py                   # Helper functions
│
├── utils/
│   ├── database_handler.py        # Database operations
│   ├── error_handler.py           # Error handling
│   └── validators.py              # Query validation
│
├── libs/
│   └── gemini_client.py           # Gemini API client
│
├── static/
│   └── images/                    # Screenshots
│
├── sql.py                         # Streamlit app
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment variables template
├── .gitignore                     # Git ignore file
├── README.md                      # Project documentation
└── LICENSE                        # License file
```

## 🖼️ Screenshots

### Home Interface
![Home Interface](static/images/home.png)

### Query Generation
![Query Generation](static/images/query_generation.png)

### Results Display
![Results](static/images/results.png)

## 🔑 API Configuration

### Getting Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key
5. Add it to your `.env` file

### API Usage Limits

- Free tier: 60 requests per minute
- Paid tier: Higher limits available
- Monitor usage in Google Cloud Console

## 📚 Examples

### Example 1: Simple Query

**Question:** "How many employees do we have?"

**Generated SQL:**
```sql
SELECT COUNT(*) as employee_count FROM employees;
```

**Answer:** "You currently have 150 employees in the database."

### Example 2: Complex Query with Joins

**Question:** "Show me the top 3 customers by total order value"

**Generated SQL:**
```sql
SELECT c.customer_name, SUM(o.order_total) as total_value
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_value DESC
LIMIT 3;
```

**Answer:** "Here are your top 3 customers by total order value:
1. ABC Corp: $125,000
2. XYZ Industries: $98,500
3. Tech Solutions: $87,200"

### Example 3: Filtering and Aggregation

**Question:** "What's the average order value for orders above $1000?"

**Generated SQL:**
```sql
SELECT AVG(order_total) as avg_order_value
FROM orders
WHERE order_total > 1000;
```

**Answer:** "The average order value for orders above $1,000 is $2,345.67"

## 🔒 Security Features

- **SQL Injection Prevention**: Query validation and parameterization
- **Error Handling**: Graceful error messages without exposing system details
- **API Key Protection**: Environment variables for sensitive data
- **Query Whitelisting**: Optional whitelist for allowed operations
- **Rate Limiting**: Prevents abuse of API calls

## 🎯 Use Cases

- **Business Intelligence**: Non-technical teams access data insights
- **Customer Support**: Quick data retrieval for support queries
- **Data Exploration**: Analysts explore databases conversationally
- **Education**: Students learn SQL through natural language
- **Reporting**: Generate ad-hoc reports without writing SQL
- **Data Migration**: Verify data transfer and integrity

## 🚀 Future Enhancements

- [ ] Multi-database connection support
- [ ] Query history and favorites
- [ ] Export results to CSV/Excel
- [ ] Data visualization integration
- [ ] Voice input support
- [ ] Multi-language support
- [ ] Query optimization suggestions
- [ ] Scheduled query execution
- [ ] Collaboration features
- [ ] Advanced analytics integration

## ⚙️ Configuration

### Database Configuration

Edit `config.py` to customize database settings:
```python
DATABASE_CONFIG = {
    'type': 'sqlite',  # or 'mysql', 'postgresql'
    'path': 'data/database.db',
    'host': 'localhost',
    'port': 3306,
    'username': 'your_username',
    'password': 'your_password',
    'database': 'your_database'
}
```

### Gemini Configuration

Customize Gemini settings in `src/gemini_client.py`:
```python
GEMINI_CONFIG = {
    'model': 'gemini-pro',
    'temperature': 0.7,
    'max_tokens': 1000,
    'top_p': 0.95
}
```

## 🐛 Troubleshooting

### Common Issues

**Issue 1: API Key Error**
```
Error: Invalid API key
Solution: Check your .env file and ensure GEMINI_API_KEY is correct
```

**Issue 2: Database Connection Failed**
```
Error: Unable to connect to database
Solution: Verify DATABASE_URL in .env and database is running
```

**Issue 3: Query Generation Failed**
```
Error: Failed to generate SQL query
Solution: Rephrase your question more clearly or check API limits
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guidelines
- Add tests for new features
- Update documentation
- Ensure all tests pass

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Contact

**Your Name**

- GitHub: [@YourUsername](https://github.com/YourUsername)
- LinkedIn: [Your LinkedIn Profile]
- Email: your.email@example.com
- Project Link: [https://github.com/YourUsername/SQL-Query-Assistant](https://github.com/YourUsername/SQL-Query-Assistant)

## 🙏 Acknowledgments

- Google Gemini API for powerful language understanding
- Streamlit for the amazing web framework
- Open-source community for inspiration and tools
- [List any datasets or resources used]

## 📚 References

- [Google Gemini Documentation](https://ai.google.dev/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [RAG Architecture Guide](https://www.anthropic.com/research/retrieval-augmented-generation)
- [SQL Best Practices](https://www.sqlstyle.guide/)

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/YourUsername/SQL-Query-Assistant?style=social)
![GitHub forks](https://img.shields.io/github/forks/YourUsername/SQL-Query-Assistant?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/YourUsername/SQL-Query-Assistant?style=social)

---

⭐ **If you find this project helpful, please give it a star!**

Made with ❤️ and powered by Google Gemini

---

**Disclaimer:** This tool is for educational and development purposes. Always review generated SQL queries before executing on production databases. Ensure proper access controls and backups are in place.
