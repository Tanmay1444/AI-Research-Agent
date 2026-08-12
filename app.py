import streamlit as st
from agents.research_agent import research_agent
import json
import os
import re
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔎",
    layout="wide"
)


# ---------------------------------
# History File
# ---------------------------------

HISTORY_FILE = "research_history.json"


def load_history():

    if os.path.exists(HISTORY_FILE):

        try:

            with open(
                HISTORY_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                if isinstance(data, list):
                    return data

        except Exception:
            return []

    return []


def save_history(history):

    with open(
        HISTORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            history,
            file,
            indent=4,
            ensure_ascii=False
        )


# ---------------------------------
# Helper Function
# ---------------------------------

def count_sources(report):

    if not report:
        return 0

    # Find Sources section
    sources_section = re.search(
        r"7\.\s*\**Sources\**(.*)",
        report,
        re.IGNORECASE | re.DOTALL
    )

    if not sources_section:

        # Backup: search simply for Sources
        sources_section = re.search(
            r"Sources(.*)",
            report,
            re.IGNORECASE | re.DOTALL
        )

    if not sources_section:
        return 0

    source_text = sources_section.group(1)

    # Count URLs
    urls = re.findall(
        r"https?://[^\s\])]+",
        source_text,
        re.IGNORECASE
    )

    return len(urls)


# ---------------------------------
# Extract Sources for PDF
# ---------------------------------

def extract_sources(report):

    sources = []

    if not report:
        return sources

    sources_section = re.search(
        r"7\.\s*\**Sources\**(.*)",
        report,
        re.IGNORECASE | re.DOTALL
    )

    if not sources_section:

        sources_section = re.search(
            r"Sources(.*)",
            report,
            re.IGNORECASE | re.DOTALL
        )

    if not sources_section:
        return sources

    source_text = sources_section.group(1)

    pattern = re.compile(
        r"(?:\d+\.\s*)?"
        r"\**Title:\**\s*(.*?)"
        r"\s*\**URL:\**\s*\[?(https?://[^\s\])]+)",
        re.IGNORECASE
    )

    matches = pattern.findall(source_text)

    for title, url in matches:

        sources.append({
            "title": title.strip(" *"),
            "url": url.strip()
        })

    return sources


# ---------------------------------
# PDF Generator
# ---------------------------------

def create_pdf(report, topic):

    pdf_path = "research_report.pdf"

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    heading_style = styles["Heading2"]
    body_style = styles["BodyText"]

    title_style.alignment = TA_CENTER

    story = []

    # ---------------------------------
    # PDF Title
    # ---------------------------------

    story.append(
        Paragraph(
            "AI Research Report",
            title_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    # ---------------------------------
    # Research Topic
    # ---------------------------------

    safe_topic = (
        str(topic)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )

    story.append(
        Paragraph(
            f"<b>Research Topic:</b> {safe_topic}",
            body_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    # ---------------------------------
    # Generated Date
    # ---------------------------------

    current_time = datetime.now().strftime(
        "%d %b %Y, %I:%M %p"
    )

    story.append(
        Paragraph(
            f"<b>Generated:</b> {current_time}",
            body_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    # ---------------------------------
    # Clean Markdown
    # ---------------------------------

    clean_report = report

    # Markdown links
    clean_report = re.sub(
        r"\[([^\]]+)\]\([^)]+\)",
        r"\1",
        clean_report
    )

    # Bold
    clean_report = re.sub(
        r"\*\*(.*?)\*\*",
        r"\1",
        clean_report
    )

    # Italic
    clean_report = re.sub(
        r"\*(.*?)\*",
        r"\1",
        clean_report
    )

    # ---------------------------------
    # Process Report
    # ---------------------------------

    for line in clean_report.split("\n"):

        line = line.strip()

        if not line:

            story.append(
                Spacer(1, 8)
            )

            continue

        # Main Heading
        if line.startswith("# "):

            heading = line[2:].strip()

            heading = (
                heading
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            story.append(
                Paragraph(
                    heading,
                    title_style
                )
            )

            story.append(
                Spacer(1, 8)
            )

        # Sub Heading
        elif line.startswith("## "):

            heading = line[3:].strip()

            heading = (
                heading
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            story.append(
                Paragraph(
                    heading,
                    heading_style
                )
            )

            story.append(
                Spacer(1, 5)
            )

        # Numbered Heading
        elif re.match(
            r"^\d+\.\s+",
            line
        ):

            safe_line = (
                line
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            story.append(
                Paragraph(
                    f"<b>{safe_line}</b>",
                    heading_style
                )
            )

            story.append(
                Spacer(1, 5)
            )

        # Bullet
        elif line.startswith("- "):

            text = line[2:].strip()

            text = (
                text
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            story.append(
                Paragraph(
                    f"• {text}",
                    body_style
                )
            )

            story.append(
                Spacer(1, 3)
            )

        # Normal Text
        else:

            line = (
                line
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            story.append(
                Paragraph(
                    line,
                    body_style
                )
            )

            story.append(
                Spacer(1, 4)
            )

    # ---------------------------------
    # Sources
    # ---------------------------------

    sources = extract_sources(report)

    if sources:

        story.append(
            Spacer(1, 15)
        )

        story.append(
            Paragraph(
                "Sources",
                heading_style
            )
        )

        for source in sources:

            title = (
                source["title"]
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            url = (
                source["url"]
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            story.append(
                Paragraph(
                    f"<b>{title}</b><br/>{url}",
                    body_style
                )
            )

            story.append(
                Spacer(1, 8)
            )

    # ---------------------------------
    # Build PDF
    # ---------------------------------

    doc.build(story)

    return pdf_path


# ---------------------------------
# Session State
# ---------------------------------

if "research_result" not in st.session_state:

    st.session_state["research_result"] = ""


if "research_topic" not in st.session_state:

    st.session_state["research_topic"] = ""


# ---------------------------------
# Load History
# ---------------------------------

research_history = load_history()


# ---------------------------------
# Custom CSS
# ---------------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .report-box {
        padding: 25px;
        border-radius: 12px;
        border: 1px solid #ddd;
        margin-top: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------
# Header
# ---------------------------------

st.markdown(
    '<div class="main-title">🔎 AI Research Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Research any topic and generate a structured AI-powered research report.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------------------------
# Sidebar
# ---------------------------------

with st.sidebar:

    st.header("⚙️ Research Settings")

    st.write(
        "Search the web, analyze reliable sources, "
        "and generate an AI-powered research report."
    )

    st.divider()

    st.subheader("📚 Research History")

    # ---------------------------------
    # Search History
    # ---------------------------------

    history_search = st.text_input(
        "🔍 Search History",
        placeholder="Search your previous research..."
    )

    # ---------------------------------
    # Filter History
    # ---------------------------------

    if history_search.strip():

        filtered_history = []

        for item in research_history:

            if isinstance(item, dict):

                history_topic = str(
                    item.get("topic", "")
                )

            else:

                history_topic = str(item)

            if (
                history_search.lower()
                in history_topic.lower()
            ):

                filtered_history.append(item)

    else:

        filtered_history = research_history


    # ---------------------------------
    # Display History
    # ---------------------------------

    if filtered_history:

        for i, item in enumerate(
            filtered_history
        ):

            if isinstance(item, dict):

                history_topic = item.get(
                    "topic",
                    "Unknown Topic"
                )

                research_date = item.get(
                    "date",
                    "Unknown date"
                )

                source_count = item.get(
                    "source_count",
                    0
                )

            else:

                history_topic = str(item)

                research_date = "Old record"

                source_count = 0


            col1, col2 = st.columns(
                [4, 1]
            )


            # ---------------------------------
            # Open Report
            # ---------------------------------

            with col1:

                if st.button(
                    f"📄 {history_topic}",
                    key=f"open_{i}",
                    use_container_width=True
                ):

                    if isinstance(item, dict):

                        st.session_state[
                            "research_topic"
                        ] = item.get(
                            "topic",
                            ""
                        )

                        st.session_state[
                            "research_result"
                        ] = item.get(
                            "report",
                            ""
                        )

                    else:

                        st.session_state[
                            "research_topic"
                        ] = item

                        st.session_state[
                            "research_result"
                        ] = ""

                    st.rerun()


            # ---------------------------------
            # Delete Report
            # ---------------------------------

            with col2:

                if st.button(
                    "🗑️",
                    key=f"delete_{i}",
                    help="Delete this research"
                ):

                    research_history.remove(item)

                    save_history(
                        research_history
                    )

                    if (
                        st.session_state[
                            "research_topic"
                        ] == history_topic
                    ):

                        st.session_state[
                            "research_topic"
                        ] = ""

                        st.session_state[
                            "research_result"
                        ] = ""

                    st.rerun()


            # ---------------------------------
            # History Metadata
            # ---------------------------------

            st.caption(
                f"🕒 {research_date} • "
                f"📚 {source_count} Sources"
            )


    else:

        if history_search.strip():

            st.caption(
                "🔎 No matching research found."
            )

        else:

            st.caption(
                "No research history yet."
            )


    st.divider()


    # ---------------------------------
    # Clear All History
    # ---------------------------------

    if st.button(
        "🗑️ Clear All History",
        use_container_width=True
    ):

        research_history = []

        save_history(
            research_history
        )

        st.session_state[
            "research_topic"
        ] = ""

        st.session_state[
            "research_result"
        ] = ""

        st.success(
            "All research history cleared."
        )

        st.rerun()


# ---------------------------------
# Research Topic
# ---------------------------------

topic = st.text_input(
    "🔍 Research Topic",
    placeholder="Example: Artificial Intelligence in Healthcare"
)


# ---------------------------------
# Generate Report
# ---------------------------------

if st.button(
    "🚀 Generate Research Report",
    use_container_width=True
):

    if not topic.strip():

        st.warning(
            "⚠️ Please enter a research topic."
        )

    else:

        with st.spinner(
            "🔎 Researching the topic... Please wait."
        ):

            try:

                result = research_agent(
                    topic
                )

                # ---------------------------------
                # Metadata
                # ---------------------------------

                current_time = datetime.now().strftime(
                    "%d %b %Y, %I:%M %p"
                )

                source_count = count_sources(
                    result
                )

                # ---------------------------------
                # Save Current Report
                # ---------------------------------

                st.session_state[
                    "research_result"
                ] = result

                st.session_state[
                    "research_topic"
                ] = topic

                # ---------------------------------
                # History Item
                # ---------------------------------

                new_history_item = {

                    "topic": topic,

                    "report": result,

                    "date": current_time,

                    "source_count": source_count,

                    "ai_generated": True
                }

                # ---------------------------------
                # Remove Old Same Topic
                # ---------------------------------

                research_history = [

                    item

                    for item in research_history

                    if (
                        item.get("topic")
                        if isinstance(item, dict)
                        else item
                    ) != topic

                ]

                # ---------------------------------
                # Add Latest Research First
                # ---------------------------------

                research_history.insert(
                    0,
                    new_history_item
                )

                # ---------------------------------
                # Save History
                # ---------------------------------

                save_history(
                    research_history
                )

                st.success(
                    "✅ Research report generated successfully!"
                )

                st.rerun()

            except Exception as e:

                st.error(
                    "❌ Something went wrong."
                )

                st.exception(e)


# ---------------------------------
# Display Report
# ---------------------------------

if st.session_state[
    "research_result"
]:

    st.divider()

    st.subheader(
        "📄 Research Report"
    )

    st.caption(
        f"Topic: "
        f"{st.session_state['research_topic']}"
    )

    result = st.session_state[
        "research_result"
    ]

    # ---------------------------------
    # Metadata Display
    # ---------------------------------

    source_count = count_sources(
        result
    )

    current_time = datetime.now().strftime(
        "%d %b %Y, %I:%M %p"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📚 Sources",
            source_count
        )

    with col2:

        st.metric(
            "🤖 Status",
            "AI Generated"
        )

    with col3:

        st.metric(
            "📝 Format",
            "Research Report"
        )

    st.caption(
        f"🕒 Generated: {current_time}"
    )


    # ---------------------------------
    # Report Display
    # ---------------------------------

    st.markdown(
        '<div class="report-box">',
        unsafe_allow_html=True
    )

    st.markdown(
    result,
    unsafe_allow_html=False
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )


    # ---------------------------------
    # Export
    # ---------------------------------

    st.divider()

    st.subheader(
        "📥 Export Report"
    )

    col1, col2, col3 = st.columns(3)


    # ---------------------------------
    # Download Markdown
    # ---------------------------------

    with col1:

        st.download_button(
            label="📄 Download Markdown",
            data=result,
            file_name="research_report.md",
            mime="text/markdown",
            use_container_width=True
        )


    # ---------------------------------
    # Download Text
    # ---------------------------------

    with col2:

        plain_text = re.sub(
            r"\[([^\]]+)\]\([^)]+\)",
            r"\1",
            result
        )

        st.download_button(
            label="📝 Download Text",
            data=plain_text,
            file_name="research_report.txt",
            mime="text/plain",
            use_container_width=True
        )


    # ---------------------------------
    # Download PDF
    # ---------------------------------

    with col3:

        try:

            pdf_file = create_pdf(
                result,
                st.session_state[
                    "research_topic"
                ]
            )

            with open(
                pdf_file,
                "rb"
            ) as pdf:

                pdf_data = pdf.read()

            st.download_button(
                label="📕 Download PDF",
                data=pdf_data,
                file_name="research_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as e:

            st.error(
                "❌ PDF generation failed."
            )

            st.exception(e)