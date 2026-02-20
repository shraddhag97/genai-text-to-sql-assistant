import streamlit as st
from db import get_connection
from llm import generate_sql

st.title("GenAI Text → SQL Assistant")

question = st.text_input("Ask your database question:")

if st.button("Generate Answer"):

    if not question:
        st.warning("Please enter a question")
        st.stop()

    # generate SQL
    sql = generate_sql(question)
    st.subheader("Generated SQL")
    st.code(sql, language="sql")

    # safety check
    forbidden = ["delete", "drop", "update", "insert", "alter", "truncate"]
    lower_sql = sql.lower()

    if not lower_sql.startswith("select") or any(word in lower_sql for word in forbidden):
        st.error("Blocked unsafe query")
        st.stop()

    # run query
    conn = get_connection()
    cursor = conn.cursor()

    try:
        import pandas as pd

        cursor.execute(sql)
        rows = cursor.fetchall()

        st.subheader("Results")

        columns = [desc[0] for desc in cursor.description]
        df = pd.DataFrame(rows, columns=columns)

        df = df.applymap(lambda x: float(x) if hasattr(x, "quantize") else x)

        st.dataframe(df)
        st.success(f"{len(df)} rows returned")

    except Exception as e:
        st.error(f"SQL Error: {e}")

    finally:
        cursor.close()
        conn.close()