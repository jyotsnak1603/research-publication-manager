import streamlit as st
import pandas as pd
from db_utils import fetch_dataframe, add_publication, assign_author
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")
st.title("📚 Research Project & Publication Manager")

menu = st.sidebar.radio("Navigation", ["Dashboard", "Add Publication", "Faculty Insights", "Recent Activity"])

if menu == "Dashboard":
    st.header("📈 Publications by Year")
    df = fetch_dataframe("SELECT * FROM publications_by_year")
    st.bar_chart(df.set_index('PUBLICATION_YEAR'))

    st.header("📊 Publications by Category")
    df2 = fetch_dataframe("""
        SELECT category, COUNT(*) AS count
        FROM publication
        GROUP BY category
        ORDER BY count DESC FETCH FIRST 5 ROWS WITH TIES
    """)
    fig1, ax1 = plt.subplots()
    ax1.pie(df2['COUNT'], labels=df2['CATEGORY'], autopct='%1.1f%%', startangle=140)
    ax1.axis('equal')
    st.pyplot(fig1)

elif menu == "Add Publication":
    st.subheader("➕ Add a New Publication")

    with st.form("pub_form"):
        pub_id = st.text_input("Publication ID")
        title = st.text_input("Title")
        summary = st.text_area("Summary")
        category = st.text_input("Category")
        pub_type = st.selectbox("Type", ["Journal", "Conference", "Workshop"])
        pub_date = st.date_input("Published Date")
        status = st.selectbox("Status", ["Draft", "Accepted", "Published"])  # ✅ NEW

        # 👇 NEW: Author type selector
        author_type = st.selectbox("Author Type", ["faculty", "student"])

        # 👇 NEW: Dynamic Author list based on type
        if author_type == "faculty":
            authors_df = fetch_dataframe("SELECT faculty_id AS id, name FROM faculty")
        else:
            authors_df = fetch_dataframe("SELECT student_id AS id, name FROM student")

        author_name = st.selectbox("Select Author", authors_df['NAME'])
        author_id = authors_df[authors_df['NAME'] == author_name]['ID'].values[0]

        submitted = st.form_submit_button("Submit")

        if submitted:
            result = add_publication(pub_id, title, summary, category, pub_type, pub_date, status)
            if result == True:
                assign_result = assign_author(pub_id, int(author_id), author_type)
                if assign_result == True:
                    st.success("✅ Publication added and author assigned successfully!")
                else:
                    st.warning(f"⚠️ Publication added, but author assignment failed: {assign_result}")
            else:
                st.error(f"❌ Failed to add publication: {result}")

elif menu == "Faculty Insights":
    st.subheader("🏆 Top Contributing Faculty")

    # Fetch all data
    df3 = fetch_dataframe("SELECT * FROM top_contributing_faculty")

    # ✅ Keep only top 10 faculties based on total publications
    df3 = df3.sort_values(by="TOTAL_PUBLICATIONS", ascending=False).head(10)

    st.dataframe(df3)

    fig2, ax2 = plt.subplots(figsize=(8, 6))  # Bigger figure for readability
    ax2.barh(df3['FACULTY_NAME'], df3['TOTAL_PUBLICATIONS'], color='skyblue')
    ax2.set_xlabel("Total Publications")
    ax2.set_ylabel("Faculty Name")
    ax2.set_title("Top 10 Contributing Faculty")
    plt.tight_layout()

    st.pyplot(fig2)


elif menu == "Recent Activity":
    st.subheader("🕒 Recently Updated Publications")
    df4 = fetch_dataframe("SELECT * FROM recent_publications")
    st.dataframe(df4)
