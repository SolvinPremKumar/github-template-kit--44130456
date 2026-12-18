
import os
import json
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv


# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Sales Data Q&A Chatbot",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "region",
    "product_category",
    "units",
    "unit_price",
    "salesperson"
]

AVAILABLE_COLUMNS = REQUIRED_COLUMNS + ["revenue"]

ALLOWED_METRICS = {
    "sum", "mean", "min", "max", "count", "rows"
}

ALLOWED_OPERATORS = {
    "eq", "ne", "gt", "gte", "lt", "lte", "contains", "in"
}

UNAVAILABLE_MESSAGE = (
    "This data does not contain that information."
)


# =====================================================
# 2. LOAD EXTERNAL PROMPT FILES
# =====================================================

def load_prompt(filename):

    prompt_path = BASE_DIR / "prompts" / filename

    if not prompt_path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {prompt_path}"
        )

    return prompt_path.read_text(encoding="utf-8").strip()


try:

    QUERY_PLAN_PROMPT = load_prompt("query_plan.txt")
    ANSWER_PROMPT = load_prompt("answer_explanation.txt")
    FOLLOWUP_PROMPT = load_prompt("follow_up_questions.txt")

except FileNotFoundError as error:

    st.error(str(error))
    st.stop()


# =====================================================
# 3. GROQ API CONNECTION
# =====================================================

def get_groq_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets.get("GROQ_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        st.error(
            "Groq API key not found. "
            "Please configure GROQ_API_KEY in your .env file."
        )
        st.stop()

    return Groq(api_key=api_key)


client = get_groq_client()


# =====================================================
# 4. CSV LOADING
# =====================================================

@st.cache_data
def load_sample_csv(path):

    return pd.read_csv(path)


def validate_and_process_data(df):

    if df.empty:
        raise ValueError("The uploaded CSV file is empty.")

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    df = df[REQUIRED_COLUMNS].copy()

    # Validate dates
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    if df["order_date"].isna().any():
        raise ValueError(
            "Invalid dates found. Use YYYY-MM-DD format."
        )

    # Validate numeric columns
    df["units"] = pd.to_numeric(
        df["units"],
        errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"],
        errors="coerce"
    )

    if df[["units", "unit_price"]].isna().any().any():
        raise ValueError(
            "Units and unit_price must contain valid numbers."
        )

    if (df["units"] < 0).any():
        raise ValueError("Units cannot be negative.")

    if (df["unit_price"] < 0).any():
        raise ValueError("Unit prices cannot be negative.")

    # Calculate revenue using Pandas
    df["revenue"] = df["units"] * df["unit_price"]

    return df


# =====================================================
# 5. AI QUERY PLANNING
# =====================================================

QUERY_SCHEMA_INSTRUCTIONS = """
Return ONLY a valid JSON object with this exact structure:

{
    "supported": true,
    "metric": "sum",
    "column": "revenue",
    "group_by": ["region"],
    "filters": [],
    "date_range": {
        "start": null,
        "end": null
    },
    "sort_by": null,
    "sort_order": "desc",
    "top_n": null
}

The available columns are:
order_id, order_date, region, product_category,
units, unit_price, salesperson, revenue.

Allowed metrics:
sum, mean, min, max, count, rows.

Allowed filter operators:
eq, ne, gt, gte, lt, lte, contains, in.

Additional rules:
- Never calculate numbers yourself.
- Use only the available columns.
- Use sum with revenue for revenue questions.
- Use sum with units for units-sold questions.
- Use count with order_id for order-count questions.
- Use rows for record-display questions.
- Use group_by for category, region or salesperson breakdowns.
- For top 3, set top_n to 3.
- For top 5, set top_n to 5.
- For a single highest or lowest result, set top_n to 1.
- Highest, top and best mean descending order.
- Lowest, bottom and least mean ascending order.
- Sort grouped results by their calculated metric.
- For date ranges, include the requested start and end dates.
- Set supported to false if the requested information
  cannot be obtained from the dataset.
- Use an empty list for no filters or groups.
- Use null for unspecified values.
- sort_order must be asc or desc.
- Return no Markdown or explanation.
"""


def generate_query_plan(question):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    QUERY_PLAN_PROMPT
                    + "\n\n"
                    + QUERY_SCHEMA_INSTRUCTIONS
                )
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    content = response.choices[0].message.content

    plan = json.loads(content)

    return validate_query_plan(plan)


# =====================================================
# 6. QUERY PLAN VALIDATION
# =====================================================

def validate_query_plan(plan):

    if not isinstance(plan, dict):
        raise ValueError("Invalid AI query plan.")

    if plan.get("supported") is not True:
        return {"supported": False}

    metric = plan.get("metric")

    if metric not in ALLOWED_METRICS:
        raise ValueError("Unsupported calculation requested.")

    column = plan.get("column")

    if column is not None and column not in AVAILABLE_COLUMNS:
        raise ValueError("Invalid calculation column.")

    if metric in {"sum", "mean"}:
        if column not in ["units", "unit_price", "revenue"]:
            raise ValueError("Invalid numeric calculation column.")

    if metric in {"min", "max"} and column is None:
        raise ValueError("A calculation column is required.")

    if metric == "count" and column not in [None, "order_id"]:
        raise ValueError("Invalid count column.")

    if metric == "rows" and column is not None:
        raise ValueError("Rows queries should not specify a metric column.")

    group_by = plan.get("group_by", [])

    if not isinstance(group_by, list):
        raise ValueError("Invalid grouping.")

    if any(
        column not in AVAILABLE_COLUMNS
        for column in group_by
    ):
        raise ValueError("Invalid grouping column.")

    filters = plan.get("filters", [])

    if not isinstance(filters, list):
        raise ValueError("Invalid filters.")

    for item in filters:

        if not isinstance(item, dict):
            raise ValueError("Invalid filter format.")

        if item.get("column") not in AVAILABLE_COLUMNS:
            raise ValueError("Invalid filter column.")

        if item.get("operator") not in ALLOWED_OPERATORS:
            raise ValueError("Invalid filter operator.")

        if "value" not in item:
            raise ValueError("Filter value is missing.")

    date_range = plan.get("date_range") or {}

    if not isinstance(date_range, dict):
        raise ValueError("Invalid date range.")

    for boundary in ["start", "end"]:

        value = date_range.get(boundary)

        if value is not None:
            pd.to_datetime(value, errors="raise")

    sort_by = plan.get("sort_by")

    if sort_by is not None and sort_by not in AVAILABLE_COLUMNS:
        raise ValueError("Invalid sorting column.")

    # Normalize sorting values
    sort_order = str(
        plan.get("sort_order") or "desc"
    ).strip().lower()

    if sort_order in [
        "descending",
        "descending order",
        "highest",
        "high to low"
    ]:
        sort_order = "desc"

    elif sort_order in [
        "ascending",
        "ascending order",
        "lowest",
        "low to high"
    ]:
        sort_order = "asc"

    elif sort_order not in ["asc", "desc"]:
        sort_order = "desc"

    top_n = plan.get("top_n")

    if top_n is not None:

        if isinstance(top_n, bool) or not isinstance(top_n, int):
            raise ValueError("Invalid result limit.")

        if not 1 <= top_n <= 100:
            raise ValueError(
                "Result limit must be between 1 and 100."
            )

    return {
        "supported": True,
        "metric": metric,
        "column": column,
        "group_by": group_by,
        "filters": filters,
        "date_range": date_range,
        "sort_by": sort_by,
        "sort_order": sort_order,
        "top_n": top_n
    }


# =====================================================
# 7. PANDAS FILTERING
# =====================================================

def apply_filter(df, item):

    column = item["column"]
    operator = item["operator"]
    value = item["value"]

    series = df[column]

    if operator == "eq":

        return df[series == value]

    if operator == "ne":

        return df[series != value]

    if operator in {"gt", "gte", "lt", "lte"}:

        if column not in [
            "units", "unit_price", "revenue", "order_date"
        ]:
            raise ValueError(
                "Comparison is not supported for this column."
            )

        if column == "order_date":
            value = pd.to_datetime(value, errors="raise")
        else:
            value = float(value)

        if operator == "gt":
            return df[series > value]

        if operator == "gte":
            return df[series >= value]

        if operator == "lt":
            return df[series < value]

        return df[series <= value]

    if operator == "contains":

        return df[
            series.astype(str).str.contains(
                str(value),
                case=False,
                na=False,
                regex=False
            )
        ]

    if operator == "in":

        if not isinstance(value, list):
            raise ValueError(
                "The in operator requires a list."
            )

        return df[series.isin(value)]

    raise ValueError("Unknown filter operator.")


# =====================================================
# 8. EXECUTE QUERY USING PANDAS
# =====================================================

def execute_query(df, plan):

    if not plan["supported"]:
        return None

    result = df.copy()

    # Apply date range
    date_range = plan.get("date_range", {})

    if date_range.get("start"):

        start = pd.to_datetime(date_range["start"])

        result = result[
            result["order_date"] >= start
        ]

    if date_range.get("end"):

        end = pd.to_datetime(date_range["end"])

        result = result[
            result["order_date"] <
            end + pd.Timedelta(days=1)
        ]

    # Apply filters
    for item in plan.get("filters", []):
        result = apply_filter(result, item)

    if result.empty:
        return result

    metric = plan["metric"]
    column = plan["column"]
    group_by = plan["group_by"]

    # Display records
    if metric == "rows":

        output = result.copy()

    # Count records
    elif metric == "count":

        if group_by:

            output = (
                result.groupby(group_by, dropna=False)
                .size()
                .reset_index(name="count")
            )

        else:

            output = pd.DataFrame({
                "count": [len(result)]
            })

    # Perform calculations
    else:

        if group_by:

            grouped = result.groupby(
                group_by,
                dropna=False
            )[column]

            if metric == "sum":
                values = grouped.sum()

            elif metric == "mean":
                values = grouped.mean()

            elif metric == "min":
                values = grouped.min()

            else:
                values = grouped.max()

            output = values.reset_index(name=metric)

        else:

            if metric == "sum":
                value = result[column].sum()

            elif metric == "mean":
                value = result[column].mean()

            elif metric == "min":
                value = result[column].min()

            else:
                value = result[column].max()

            output = pd.DataFrame({
                metric: [value]
            })

    # Sort results
    sort_by = plan.get("sort_by")

    if sort_by and sort_by in output.columns:

        output = output.sort_values(
            by=sort_by,
            ascending=plan["sort_order"] == "asc"
        )

    elif metric in output.columns and metric != "rows":

        output = output.sort_values(
            by=metric,
            ascending=plan["sort_order"] == "asc"
        )

    # Apply top N
    if plan.get("top_n"):
        output = output.head(plan["top_n"])

    return output.reset_index(drop=True)


# =====================================================
# 9. AI ANSWER GENERATION
# =====================================================

def generate_answer(question, result):

    result_text = result.head(100).to_string(index=False)

    prompt = f"""
{ANSWER_PROMPT}

USER QUESTION:
{question}

PANDAS RESULTS:
{result_text}

NUMBER OF RESULT ROWS:
{len(result)}

Remember:
Only explain the supplied results.
Never calculate or invent numbers.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


# =====================================================
# 10. FOLLOW-UP QUESTION GENERATION
# =====================================================

def generate_followups(question):

    prompt = f"""
{FOLLOWUP_PROMPT}

USER'S QUESTION:
{question}

Return a JSON object containing a "questions" array
with exactly two relevant follow-up questions.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    data = json.loads(
        response.choices[0].message.content
    )

    questions = data.get("questions", [])

    if not isinstance(questions, list):
        return []

    return [
        question
        for question in questions[:2]
        if isinstance(question, str)
    ]


# =====================================================
# 11. STREAMLIT USER INTERFACE
# =====================================================

st.title("📊 Sales Data Q&A Chatbot")

st.caption(
    "Ask questions about your sales data in plain English."
)

# Sidebar
st.sidebar.header("📂 Upload Sales Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload sales_transactions.csv",
    type=["csv"]
)

st.sidebar.markdown("---")
st.sidebar.subheader("Required columns")

for column in REQUIRED_COLUMNS:
    st.sidebar.write(f"• {column}")


# =====================================================
# 12. LOAD DATASET
# =====================================================

try:

    if uploaded_file is not None:

        raw_df = pd.read_csv(uploaded_file)

        st.info("Using your uploaded sales dataset.")

    else:

        sample_path = BASE_DIR / "data" / "sales_transactions.csv"

        if not sample_path.exists():

            st.warning(
                "Upload a CSV file or place "
                "sales_transactions.csv inside the data folder."
            )

            st.stop()

        raw_df = load_sample_csv(str(sample_path))

        st.info("Using the sample sales dataset.")

    df = validate_and_process_data(raw_df)

except Exception as error:

    st.error(
        f"Unable to load the dataset: {error}"
    )

    st.stop()


# =====================================================
# 13. DATASET OVERVIEW
# =====================================================

st.header("📈 Sales Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Records",
    f"{len(df):,}"
)

col2.metric(
    "Total Revenue",
    f"₹{df['revenue'].sum():,.2f}"
)

col3.metric(
    "Total Units Sold",
    f"{df['units'].sum():,.0f}"
)

with st.expander("Preview Sales Data"):

    st.dataframe(
        df.head(20),
        use_container_width=True
    )


# =====================================================
# 14. CHAT HISTORY
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("table") is not None:

            st.dataframe(
                message["table"],
                use_container_width=True
            )

        if message.get("plan") is not None:

            with st.expander("View Query Plan"):
                st.json(message["plan"])

        if message.get("followups"):

            st.markdown("**Suggested follow-up questions:**")

            for followup in message["followups"]:
                st.markdown(f"- {followup}")


# =====================================================
# 15. CHAT PROCESSING
# =====================================================

question = st.chat_input(
    "Ask something about your sales data..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:

            with st.spinner("Analyzing your question..."):

                # Generate query plan
                plan = generate_query_plan(question)

                # Unsupported question
                if not plan["supported"]:

                    answer = UNAVAILABLE_MESSAGE

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                else:

                    # Execute calculations using Pandas
                    result = execute_query(df, plan)

                    if result is None or result.empty:

                        answer = "No matching records were found."

                        st.markdown(answer)

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "plan": plan
                        })

                    else:

                        # Generate explanation
                        answer = generate_answer(
                            question,
                            result
                        )

                        st.markdown(answer)

                        # Display results
                        st.subheader("📋 Query Results")

                        st.dataframe(
                            result,
                            use_container_width=True
                        )

                        # Display query plan
                        with st.expander("View Query Plan"):
                            st.json(plan)

                        # Generate follow-up questions
                        try:

                            followups = generate_followups(question)

                        except Exception:

                            followups = []

                        if followups:

                            st.markdown(
                                "**Suggested follow-up questions:**"
                            )

                            for followup in followups:
                                st.markdown(f"- {followup}")

                        # Save assistant response
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "table": result,
                            "plan": plan,
                            "followups": followups
                        })

        except json.JSONDecodeError:

            st.error(
                "The AI returned an invalid response. "
                "Please try again."
            )

        except Exception as error:

            st.error(
                f"Unable to process your question: {error}"
            )


# =====================================================
# END OF APPLICATION
# =====================================================
