
import streamlit as st
import pandas as pd

from database import (
    create_database,
    save_enquiry,
    get_enquiries
)

from ai_assistant import generate_sales_assistance


# Initialize database
create_database()


# Application title
st.title("AI Sales Enquiry Assistant")

st.write(
    "Welcome to our AI-powered business enquiry system!"
)

st.divider()


# =====================================
# BUSINESS ENQUIRY DASHBOARD
# =====================================

st.header("Business Enquiry Dashboard")

records = get_enquiries()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Customer Name",
            "Phone",
            "Enquiry",
            "AI Summary",
            "Suggested Reply",
            "Category",
            "Priority"
        ]
    )

    total = len(df)

    high = (df["Priority"].str.lower() == "high").sum()
    medium = (df["Priority"].str.lower() == "medium").sum()
    low = (df["Priority"].str.lower() == "low").sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Enquiries", total)
    col2.metric("High Priority", high)
    col3.metric("Medium Priority", medium)
    col4.metric("Low Priority", low)

    # Category-wise statistics
    st.subheader("Category-wise Enquiries")

    category_counts = (
        df["Category"]
        .replace("", "Unknown")
        .value_counts()
    )

    st.bar_chart(category_counts)

else:

    st.info("No enquiry data available yet.")


st.divider()


# =====================================
# CUSTOMER ENQUIRY FORM
# =====================================

st.header("Submit Customer Enquiry")

customer_name = st.text_input("Customer Name")

phone = st.text_input("Phone Number")

enquiry = st.text_area("What do you need?")


if st.button("Submit Enquiry"):

    if customer_name.strip() and enquiry.strip():

        try:

            with st.spinner("AI is analyzing your enquiry..."):

                # Generate AI response
                ai_result = generate_sales_assistance(
                    customer_name,
                    enquiry
                )

                # Separate category and priority
                if "CATEGORY:" in ai_result:

                    parts = ai_result.split(
                        "CATEGORY:", 1
                    )

                    ai_text = parts[0].strip()
                    classification = parts[1].strip()

                else:

                    ai_text = ai_result.strip()
                    classification = ""

                category = "Other"
                priority = "Low"

                if "PRIORITY:" in classification:

                    category_part, priority_part = classification.split(
                        "PRIORITY:", 1
                    )

                    category = category_part.strip()
                    priority = priority_part.strip()

                elif classification:

                    category = classification.strip()

                # Extract summary and suggested reply
                summary = ""
                suggested_reply = ""

                if "SUGGESTED REPLY:" in ai_text:

                    sections = ai_text.split(
                        "SUGGESTED REPLY:", 1
                    )

                    summary = sections[0].replace(
                        "SUMMARY:", ""
                    ).strip()

                    suggested_reply = sections[1].strip()

                else:

                    suggested_reply = ai_text

                # Fallback summary
                if not summary:

                    summary = (
                        f"{customer_name} is enquiring about: "
                        f"{enquiry.strip()}"
                    )

                # Save enquiry to database
                save_enquiry(
                    customer_name,
                    phone,
                    enquiry,
                    summary,
                    suggested_reply,
                    category,
                    priority
                )

            st.success("Enquiry saved successfully!")

            # Display AI results
            st.subheader("AI Enquiry Summary")

            st.write(summary)

            st.subheader("AI Suggested Customer Reply")

            st.write(suggested_reply)

            # Display classification
            st.subheader("Enquiry Classification")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Category",
                    category
                )

            with col2:

                st.metric(
                    "Priority",
                    priority
                )

        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )

    else:

        st.warning(
            "Please enter your name and enquiry."
        )


st.divider()


# =====================================
# CUSTOMER ENQUIRY RECORDS
# =====================================

st.header("Customer Enquiry Records")

records = get_enquiries()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Customer Name",
            "Phone",
            "Enquiry",
            "AI Summary",
            "Suggested Reply",
            "Category",
            "Priority"
        ]
    )

    # Customer search
    st.subheader("Search Customer")

    search = st.text_input(
        "Enter customer name or enquiry"
    )

    filtered_df = df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df["Customer Name"].str.contains(
                search,
                case=False,
                na=False
            )
            |
            filtered_df["Enquiry"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # Priority filter
    st.subheader("Filter by Priority")

    priority_filter = st.selectbox(
        "Select Priority",
        ["All", "High", "Medium", "Low"]
    )

    if priority_filter != "All":

        filtered_df = filtered_df[
            filtered_df["Priority"].str.lower()
            == priority_filter.lower()
        ]

    # Display records
    st.write(
        f"Showing {len(filtered_df)} enquiries"
    )

    st.dataframe(
        filtered_df,
        width="stretch"
    )

    # CSV download
    csv_data = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download All Enquiries as CSV",
        data=csv_data,
        file_name="customer_enquiries.csv",
        mime="text/csv"
    )

else:

    st.info("No enquiries submitted yet.")
