# 📊 Sales Data Q&A Chatbot

An AI-powered chatbot that allows users to ask questions about sales transaction data using natural language. It uses Groq LLM for understanding questions and Pandas for accurate data processing and calculations.

## 🚀 Project Overview

The Sales Data Q&A Chatbot simplifies sales data analysis by allowing users to ask questions in plain English instead of writing SQL queries or manually analyzing spreadsheets.

Users can upload a CSV file and ask questions about revenue, orders, product categories, regions, salespersons, and sales performance.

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
sales-data-chatbot/
│
├── data/
│   └── sales_transactions.csv
│
├── prompts/
│   ├── query_plan.txt
│   ├── answer_explanation.txt
│   └── follow_up_questions.txt
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── test-log.md
```

## 📊 Dataset Description

The project uses a sample sales transaction dataset containing 300 records.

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
git clone YOUR_GITHUB_REPOSITORY_URL
cd sales-data-chatbot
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

Create a `.env` file in the project root.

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

The chatbot has been tested with the following examples:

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

The results were cross-checked against independent Pandas calculations.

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

The application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub repository.
4. Select `app.py` as the main application file.
5. Configure `GROQ_API_KEY` and `GROQ_MODEL` in the app's Secrets settings.
6. Deploy the application.

**Live Application:** Add your deployed Streamlit URL here.

## 👨‍💻 Project Information

**Project Name:** Sales Data Q&A Chatbot

**Category:** Artificial Intelligence / Data Analytics

**Framework:** Streamlit

**Language:** Python

**LLM Provider:** Groq

---

*This project demonstrates how Large Language Models can be combined with Pandas to make sales data analysis easier, more accessible, and more reliable.*
