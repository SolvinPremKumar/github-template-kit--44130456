# Testing Evidence – Sales Data Q&A Chatbot

## Project Information

- **Project:** AI-05 – Sales Data Q&A Chatbot
- **Developer:** Solvin Prem Kumar
- **Application:** Streamlit Community Cloud
- **Testing Type:** Live application functional testing

## 1. Testing Objective

The objective of testing was to verify whether the deployed chatbot could understand natural-language sales questions, generate appropriate query plans, perform calculations using Pandas, explain the results, and suggest relevant follow-up questions.

## 2. Test Cases and Results

### Test Case 1 – Total Revenue

**User Question:**

What is the total revenue?

**Observed Result:**

The chatbot returned a total revenue of 30,605,484.

**Verification:**

The answer was displayed successfully by the deployed application.

**Status:** Passed

### Test Case 2 – Revenue by Region

**User Question:**

Show me the revenue by region.

**Observed Result:**

| Region | Revenue |
|---|---:|
| South | 8,789,129 |
| West | 7,963,977 |
| East | 7,172,925 |
| North | 6,679,453 |

**Verification:**

The AI-generated explanation matched the displayed Pandas query results.

**Status:** Passed

### Test Case 3 – Top 3 Salespeople by Revenue

**User Question:**

Who are the top 3 salespeople by revenue?

**Observed Result:**

| Rank | Salesperson | Revenue |
|---:|---|---:|
| 1 | Divya | 4,696,467 |
| 2 | Priya | 4,578,213 |
| 3 | Karthik | 4,534,779 |

**Verification:**

The chatbot returned the three salespeople in descending order of revenue.

**Status:** Passed

### Test Case 4 – Highest Revenue Product Category

**User Question:**

Which product category generated the highest revenue?

**Observed Result:**

- **Product Category:** Electronics
- **Revenue:** 14,616,616

**Verification:**

The chatbot correctly identified the highest-revenue category, and the explanation matched the query result.

**Status:** Passed

### Test Case 5 – Date-Based Revenue Filtering

**User Question:**

What is the revenue in March 2025?

**Observed Result:**

- **Month:** March 2025
- **Revenue:** 3,314,294

**Verification:**

The chatbot returned the filtered revenue and generated two relevant follow-up questions about regional and product-category revenue for March 2025.

**Status:** Passed

## 3. Testing Summary

Five functional test cases were performed using the deployed Streamlit application.

| Test Case | Result |
|---|---|
| Total revenue | Passed |
| Revenue by region | Passed |
| Top 3 salespeople | Passed |
| Highest-revenue product category | Passed |
| March 2025 revenue | Passed |

**Overall Result:** All five selected test cases passed during live application testing.

## 4. Conclusion

The live testing demonstrated that the deployed Sales Data Q&A Chatbot could process the selected natural-language questions, display calculated results, generate explanations, and provide relevant follow-up questions.

The testing provided practical evidence of the integration of Groq API, structured query planning, Pandas calculations, and Streamlit application development.
## 5. Screenshots of Live Application Testing

The following screenshots provide visual evidence of the five functional test cases performed using the deployed application.

### Test 1 – Total Revenue
![Total revenue test](screenshots/01-total-revenue.png)

### Test 2 – Revenue by Region
![Revenue by region test](screenshots/02-revenue-by-region.png)

### Test 3 – Top 3 Salespeople
![Top 3 salespeople test](screenshots/03-top-salespeople.png)

### Test 4 – Highest Revenue Product Category
![Highest revenue product category test](screenshots/04-top-product-category.png)

### Test 5 – March 2025 Revenue
![March 2025 revenue test](screenshots/05-march-2025-revenue.png)

### GitHub Portfolio Evidence
![GitHub portfolio README](screenshots/06-github-portfolio.png)