# Prompt Engineering Templates and Work Samples

**Project:** AI-05 - Sales Data Q&A Chatbot  
**Developer:** Solvin Prem Kumar  
**Technology:** Python, Streamlit, Pandas, Groq API

## 1. Introduction

Prompt engineering was an important part of developing the Sales Data Q&A Chatbot.

The project uses Large Language Models (LLMs) to understand natural-language questions, generate structured query plans, explain verified results, and suggest relevant follow-up questions.

This document presents five prompt-engineering examples, including initial prompt approaches, improved prompts, explanations of improvements, and self-assessment scores.

**Implementation transparency:**

- Examples 1, 2, and 3 are based on prompts implemented in the chatbot.
- Examples 4 and 5 are additional portfolio prompt-engineering examples. They are not claimed as separate implemented prompt files or application features.

The initial prompts below are illustrative baseline versions created for comparison. They are not claimed to be recovered historical versions of the original development prompts.

## 2. Scoring Method

Each improved prompt is evaluated using the following self-assessment rubric.

| Criterion | Maximum score |
|---|---:|
| Clarity | 2 |
| Context | 2 |
| Constraints | 2 |
| Output format | 2 |
| Reliability | 2 |
| **Total** | **10** |

These scores represent qualitative self-assessment, not measured model accuracy or independent evaluator results.

---

## 3. Prompt Example 1 - Natural Language Query Planning

**Implementation status:** Implemented in `prompts/query_plan.txt`, with additional schema instructions in `app.py`.

### Objective

Convert a user's natural-language sales question into a structured JSON query plan that can be processed using Pandas.

### Before - Illustrative initial prompt

```text
Understand the user's sales question and generate a query
to find the requested information.

Return the result in JSON.
```

### After - Improved prompt

```text
You are an accurate query planner for a sales data chatbot.

Convert the user's natural-language question into a structured JSON query plan.

IMPORTANT:
- Never calculate or guess numerical answers.
- All calculations must be performed by Pandas.
- Use only the available dataset columns.
- Never invent columns or information.

AVAILABLE COLUMNS:
order_id, order_date, region, product_category,
units, unit_price, salesperson, revenue.

ALLOWED METRICS:
sum, mean, min, max, count, rows.

ALLOWED FILTER OPERATORS:
eq, ne, gt, gte, lt, lte, contains, in.

OUTPUT FORMAT:
Return only valid JSON with these fields:
supported, metric, column, group_by, filters,
date_range, sort_by, sort_order, top_n.

QUERY RULES:

1. Revenue questions:
- Total revenue: sum of revenue.
- Average revenue: mean of revenue.
- Revenue by region: group by region.
- Revenue by category: group by product_category.
- Revenue by salesperson: group by salesperson.

2. Unit questions:
- Total units: sum of units.
- Units by category: group by product_category.
- Highest units: descending order.

3. Order questions:
- Number of orders: count records using order_id.
- Orders by region: group by region.
- Show records: use rows.

4. Ranking questions:
- Highest, maximum, top or best: descending.
- Lowest, minimum, bottom or least: ascending.
- Top 3: top_n = 3.
- Top 5: top_n = 5.
- One winner: top_n = 1.
- Rank using the requested metric.
- Do not confuse revenue with units sold.

5. Date questions:
- Convert requested periods into start and end dates.
- For a month, use its first and last calendar dates.
- For a year, use January 1 through December 31.

6. Filtering:
- Use filters for region, category and salesperson.
- Use only valid columns and allowed operators.

7. Unsupported questions:
- Set supported=false if the information is unavailable.
- Never guess missing information.

8. General rules:
- Use [] when there are no groups or filters.
- Use null for unspecified values.
- sort_order must be asc or desc.
- Return valid JSON only.
```
### Improvements

- Defined the chatbot's role clearly.
- Specified available dataset columns.
- Restricted calculations to Pandas.
- Defined allowed metrics and filter operators.
- Established a structured JSON output format.
- Added rules for ranking, grouping and date filtering.

### Self-assessment

| Criterion | Score |
|---|---:|
| Clarity | 2/2 |
| Context | 2/2 |
| Constraints | 2/2 |
| Output format | 2/2 |
| Reliability | 2/2 |
| **Total** | **10/10** |

**Reason:** The improved prompt provides detailed instructions and a defined output structure, reducing ambiguity in query planning.

---

## 4. Prompt Example 2 - Answer Explanation

**Implementation status:** Implemented in `prompts/answer_explanation.txt`.

### Objective

Generate a concise explanation using results already calculated by Pandas.

### Before - Illustrative initial prompt

```text
Answer the user's question using the sales data.

Explain the result clearly.
```

### After - Improved prompt

```text
You are an assistant that explains verified sales data results.

Your task is to explain the results calculated by Pandas.

RULES:
1. Answer the user's question in 1-2 sentences.
2. Use only the supplied Pandas results.
3. Never invent, estimate or calculate numbers.
4. Do not introduce information that is not present
   in the results.
5. Clearly identify the relevant region, product
   category or salesperson.
6. For ranking questions, explain the ranking
   in the correct order.
7. For empty results, do not invent an answer.
8. Use clear and simple language.
9. Keep the response concise and professional.
10. All numerical answers must come from Pandas
    calculations.
```

### Improvements

- Clearly separated AI explanation from numerical calculations.
- Prevented unsupported numerical claims.
- Restricted the response to verified results.
- Added instructions for rankings and empty results.
- Established a concise response length.

### Self-assessment

| Criterion | Score |
|---|---:|
| Clarity | 2/2 |
| Context | 2/2 |
| Constraints | 2/2 |
| Output format | 2/2 |
| Reliability | 2/2 |
| **Total** | **10/10** |

**Reason:** The prompt establishes clear boundaries between AI-generated explanations and Pandas-calculated results.

---

## 5. Prompt Example 3 - Follow-up Question Generation

**Implementation status:** Implemented in `prompts/follow_up_questions.txt`.

### Objective

Generate two relevant follow-up questions based on the user's previous sales question.

### Before - Illustrative initial prompt

```text
Suggest some questions that the user can ask next
about the sales data.
```

### After - Improved prompt

```text
You are an assistant that suggests useful follow-up
questions for a sales data chatbot.

AVAILABLE DATASET COLUMNS:
order_id, order_date, region, product_category,
units, unit_price, salesperson, revenue.

RULES:
1. Suggest exactly two follow-up questions.
2. Questions must be relevant to the user's previous
   question.
3. Questions must be answerable using the available
   columns.
4. Do not suggest questions about unavailable information.
5. Keep each question short and clear.
6. Avoid repeating the user's original question.
7. Do not provide answers to the suggested questions.
8. Return valid JSON in this format:

{
  "questions": [
    "First follow-up question?",
    "Second follow-up question?"
  ]
}
```

### Improvements

- Defined the exact number of questions.
- Restricted suggestions to available dataset information.
- Made questions relevant to the previous conversation.
- Prevented repetition of the original question.
- Specified a JSON response format.

### Self-assessment

| Criterion | Score |
|---|---:|
| Clarity | 2/2 |
| Context | 2/2 |
| Constraints | 2/2 |
| Output format | 2/2 |
| Reliability | 2/2 |
| **Total** | **10/10** |

**Reason:** The improved prompt gives precise instructions about relevance, quantity, available information and response formatting.

---

## 6. Prompt Example 4 - Dataset Validation

**Implementation status:** Additional portfolio example. Dataset validation is part of the project development, but this is not a separately implemented LLM prompt.

### Objective

Define clear validation requirements for a sales dataset before allowing it to be processed.

### Before - Illustrative initial prompt

```text
Check whether the sales CSV file is valid.
```

### After - Improved prompt

```text
You are a data quality assistant for a sales analytics
application.

Review the supplied dataset information and identify
potential data quality problems.

REQUIRED COLUMNS:
order_id, order_date, region, product_category,
units, unit_price, salesperson.

VALIDATION REQUIREMENTS:
1. Check whether all required columns are present.
2. Identify missing or null values.
3. Check whether units contain valid numeric values.
4. Check whether unit_price contains valid numeric values.
5. Check whether order_date contains valid dates.
6. Identify duplicate order identifiers.
7. Identify invalid or inconsistent records.
8. Do not invent missing values or silently modify data.

OUTPUT:
Return a structured report containing:
- Overall validation status.
- Missing columns.
- Missing value observations.
- Invalid data observations.
- Recommended corrective actions.

Clearly distinguish confirmed problems from
potential data quality concerns.
```

### Improvements

- Specified the required dataset columns.
- Defined individual validation checks.
- Established a structured reporting format.
- Prevented invented corrections.
- Distinguished confirmed problems from potential issues.

### Self-assessment

| Criterion | Score |
|---|---:|
| Clarity | 2/2 |
| Context | 2/2 |
| Constraints | 2/2 |
| Output format | 2/2 |
| Reliability | 1/2 |
| **Total** | **9/10** |

**Reason:** The prompt provides clear validation requirements. Actual validation still requires programmatic checks against the original dataset.

---

## 7. Prompt Example 5 - Unsupported Question Handling

**Implementation status:** Additional portfolio refinement. Unsupported-question handling exists in the chatbot, but this exact standalone prompt is not separately implemented.

### Objective

Prevent the chatbot from generating misleading answers when a user asks questions that cannot be answered using the available sales dataset.

### Before - Illustrative initial prompt

```text
If you cannot answer a question, tell the user.
```

### After - Improved prompt

```text
You are a query planning assistant for a sales
data chatbot.

Your responsibility is to determine whether a user's
question can be answered using the available dataset.

AVAILABLE COLUMNS:
order_id, order_date, region, product_category,
units, unit_price, salesperson, revenue.

RULES:
1. Check whether the requested information exists
   in the available dataset.
2. Do not invent columns or missing information.
3. Do not assume facts that cannot be verified.
4. If the question is answerable, create an appropriate
   structured query plan.
5. If the question is unsupported, set supported
   to false.
6. Never fabricate numerical results.
7. Do not generate an answer for unsupported questions.

OUTPUT:
Return only valid JSON using the expected query-plan
structure.

For unsupported questions, clearly indicate:
supported: false
```

### Improvements

- Defined the chatbot's available data boundaries.
- Established explicit unsupported-question handling.
- Prevented invented dataset information.
- Required a machine-readable response.
- Improved transparency when requested information is unavailable.

### Self-assessment

| Criterion | Score |
|---|---:|
| Clarity | 2/2 |
| Context | 2/2 |
| Constraints | 2/2 |
| Output format | 2/2 |
| Reliability | 1/2 |
| **Total** | **9/10** |

**Reason:** The prompt clearly defines unsupported-question behaviour. Its reliability depends on correct implementation and validation in the application.

---

## 8. Overall Prompt Evaluation

| Example | Implementation status | Score |
|---|---|---:|
| Natural-language query planning | Implemented | 10/10 |
| Answer explanation | Implemented | 10/10 |
| Follow-up generation | Implemented | 10/10 |
| Dataset validation | Portfolio example | 9/10 |
| Unsupported questions | Portfolio example | 9/10 |
| **Overall self-assessment** | | **48/50** |

**Overall self-assessment: 96%**

This percentage is the average of the five qualitative self-assessment scores. It is not a model accuracy score, benchmark result or evaluator grade.

## 9. Conclusion

This prompt-engineering exercise helped me understand how detailed instructions improve the reliability and usefulness of AI applications.

I learned to define the model's role, provide relevant context, establish constraints, specify structured output formats and prevent unsupported responses.

In my Sales Data Q&A Chatbot, prompt engineering helps the LLM understand questions and explain results, while Pandas performs the actual numerical calculations.

The most important lesson was that an effective AI application requires more than a good prompt. It also needs structured data, validation, error handling and proper testing.

---

**Created by:** Solvin Prem Kumar  
**Project:** AI-05 - Sales Data Q&A Chatbot
