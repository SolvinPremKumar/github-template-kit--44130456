# 📊 Sales Data Q&A Chatbot

An AI-powered chatbot that allows users to ask questions about sales transaction data using natural language. It uses Groq LLM for understanding questions and Pandas for accurate data processing and calculations.

## 🚀 Project Overview

The Sales Data Q&A Chatbot simplifies sales data analysis by allowing users to ask questions in plain English instead of writing SQL queries or manually analyzing spreadsheets.

Users can upload a CSV file and ask questions about revenue, orders, product categories, regions, salespersons, and sales performance.

**Live Application:** [Open Sales Data Q&A Chatbot](https://app-template-kit--44130456-rujjwl29ve5dskgfeltivb.streamlit.app/)

## ✨ Features

- Upload and preview sales transaction CSV files.
- Automatically calculate revenue using units × unit price.
- Ask questions using natural language.
- Analyze revenue by region, category, and salesperson.
- Calculate total orders and units sold.
- Identify highest and lowest performers.
- Generate Top 3 and Top 5 rankings.
- Filter sales data by date.
- Display query plans and calculated results.
- Generate relevant follow-up questions.
- Handle unsupported questions appropriately.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| Pandas | Data processing and calculations |
| Groq API | Natural-language query understanding and explanations |
| LLM | Convert questions into structured query plans |

## 📁 Project Structure

```text
4.mini-project/
└── sales-data-chatbot/
    ├── data/
    │   └── sales_transactions.csv
    ├── prompts/
    │   ├── query_plan.txt
    │   ├── answer_explanation.txt
    │   └── follow_up_questions.txt
    ├── app.py
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    ├── README.md
    └── test-log.md
```

## 📊 Dataset Description

The project uses a sample synthetic sales transaction dataset containing 300 records.

The dataset includes:

- order_id
- order_date
- region
- product_category
- units
- unit_price
- salesperson

The revenue column is calculated automatically:

**Revenue = Units × Unit Price**

The sample dataset contains sales information across four regions: North, South, East, and West.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SolvinPremKumar/github-template-kit--44130456.git
cd github-template-kit--44130456/4.mini-project/sales-data-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Never upload your actual `.env` file or API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 System Workflow

1. The user uploads a sales CSV file or uses the sample dataset.
2. Pandas validates the dataset and calculates revenue.
3. The user submits a natural-language question.
4. Groq processes the question and generates a structured JSON query plan.
5. The application validates the query plan.
6. Pandas applies filters and performs the requested calculations.
7. Groq explains the verified Pandas results.
8. The chatbot displays the answer, result table, query plan, and suggested follow-up questions.

**Important:** All numerical calculations are performed using Pandas. The LLM does not calculate or invent sales figures.

## 📝 Prompt Engineering

The project uses three separate prompt files:

**1. query_plan.txt**

Converts natural-language questions into structured JSON query plans. It includes instructions for filtering, grouping, date ranges, sorting, and rankings.

**2. answer_explanation.txt**

Ensures that answers are concise and based only on the results calculated by Pandas.

**3. follow_up_questions.txt**

Generates two relevant follow-up questions using the available dataset columns.

## 🧪 Testing and Results

The chatbot was tested with multiple questions using the sample dataset.

| Test | Question | Result |
|---|---|---|
| 1 | Total revenue by region | Passed |
| 2 | Revenue by product category | Passed |
| 3 | Number of orders by region | Passed |
| 4 | Revenue by salesperson | Passed |
| 5 | Revenue generated in March 2025 | Passed |
| 6 | Top 3 salespeople by revenue | Passed |
| 7 | Unsupported customer age-group question | Passed |
| 8 | Sales records for North region | Passed |
| 9 | Revenue for January 2026 | No matching records |
| 10 | Highest revenue category | Passed |

The results were cross-checked against independent Pandas calculations. Five calculations were manually verified and matched.

### Live Deployment Testing

The deployed Streamlit application was tested successfully using natural-language questions, including:

- What is the total revenue?
- Show me the revenue by region.
- Who are the top 3 salespeople by revenue?
- Which product category generated the highest revenue?
- What is the revenue in March 2025?

The live application returned correct answers for the questions tested.

### Prompt Improvement

The query-planning prompt was improved by adding explicit instructions for highest, lowest, Top 3, and Top 5 ranking questions.

The updated prompt was tested using:

"Show me the top 3 salespeople ranked by total revenue."

The chatbot returned the correct ranking:

1. Divya — ₹46,96,467
2. Priya — ₹45,78,213
3. Karthik — ₹45,34,779

All three values matched the independent Pandas calculations.

## 🔐 Responsible AI Considerations

- Numerical calculations are performed using Pandas.
- AI-generated query plans are validated before execution.
- Only permitted dataset columns and operations are accepted.
- Unsupported questions receive the response: "This data does not contain that information."
- API keys are stored in environment variables or deployment secrets.
- The application does not send the complete CSV dataset to the LLM.
- Invalid query plans and API errors are handled.

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

Deployment details:

- **GitHub Repository:** [github-template-kit--44130456](https://github.com/SolvinPremKumar/github-template-kit--44130456)
- **Branch:** `main`
- **Main application file:** `4.mini-project/sales-data-chatbot/app.py`
- **LLM Provider:** Groq
- **Model:** `openai/gpt-oss-120b`
- **Deployment Platform:** Streamlit Community Cloud

The Groq API key is configured securely through the Streamlit application Secrets settings and is not stored in the GitHub repository.

### 🌐 Live Application

[Launch Sales Data Q&A Chatbot](https://app-template-kit--44130456-rujjwl29ve5dskgfeltivb.streamlit.app/)

## 👨‍💻 Project Information

**Project Name:** Sales Data Q&A Chatbot

**Category:** Artificial Intelligence / Data Analytics

**Framework:** Streamlit

**Language:** Python

**LLM Provider:** Groq

---

*This project demonstrates how Large Language Models can be combined with Pandas to make sales data analysis easier, more accessible, and more reliable.*
## Skills Learned

Through this project, I developed practical skills in the following areas:

### Programming and Development
- Python programming and application development.
- Building interactive web applications using Streamlit.
- Working with CSV files and structured datasets.

### Data Analytics
- Data cleaning and validation using Pandas.
- Data filtering, grouping, sorting and aggregation.
- Performing accurate numerical calculations.
- Analysing sales performance and generating rankings.

### Artificial Intelligence
- Integrating Large Language Models using the Groq API.
- Writing and managing AI prompt templates.
- Converting natural-language questions into structured JSON query plans.
- Validating AI-generated responses before execution.
- Using AI to generate explanations and follow-up questions.

### Software Engineering
- Debugging API and environment configuration issues.
- Managing environment variables securely.
- Testing application functionality.
- Using Git and GitHub for version control.
- Deploying applications using Streamlit Community Cloud.
