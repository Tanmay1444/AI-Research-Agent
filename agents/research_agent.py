from google import genai
from dotenv import load_dotenv
from ddgs import DDGS
import os
import re

load_dotenv()


# ---------------------------------
# Gemini Client
# ---------------------------------

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. "
        "Please add it to your .env file."
    )

client = genai.Client(
    api_key=API_KEY
)


# ---------------------------------
# Source Quality Check
# ---------------------------------

def is_quality_source(url: str) -> bool:

    trusted_domains = [
        ".gov",
        ".edu",
        "who.int",
        "nih.gov",
        "ncbi.nlm.nih.gov",
        "pubmed.ncbi.nlm.nih.gov",
        "nature.com",
        "sciencedirect.com",
        "springer.com",
        "mayoclinic.org",
        "harvard.edu",
        "stanford.edu",
        "nasa.gov"
    ]

    lower_url = url.lower()

    for domain in trusted_domains:

        if domain in lower_url:
            return True

    return False


# ---------------------------------
# Web Search
# ---------------------------------

def web_search(topic: str):

    try:

        with DDGS() as ddgs:

            results = list(
                ddgs.text(
                    topic,
                    max_results=8
                )
            )

    except Exception as e:

        print("Web search error:", e)

        return []


    filtered_results = []


    for result in results:

        title = result.get("title", "")
        url = result.get("href", "")
        body = result.get("body", "")

        if title and url and body:

            filtered_results.append(
                {
                    "title": title,
                    "url": url,
                    "body": body,
                    "trusted": is_quality_source(url)
                }
            )


    # ---------------------------------
    # Trusted Sources First
    # ---------------------------------

    filtered_results.sort(
        key=lambda x: x["trusted"],
        reverse=True
    )


    # Maximum 6 sources
    return filtered_results[:6]


# ---------------------------------
# Clean Text
# ---------------------------------

def clean_text(text):

    if not text:
        return ""

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ---------------------------------
# Web Search Fallback Report
# ---------------------------------

def create_fallback_report(topic, search_results):

    report = f"# Research Report: {topic}\n\n"

    report += (
        "⚠️ **Gemini AI report generation is currently "
        "unavailable because the API quota has been "
        "exceeded.**\n\n"
    )

    report += (
        "The following information was collected "
        "successfully from the web search.\n\n"
    )

    report += "## Web Search Results\n\n"


    for i, result in enumerate(
        search_results,
        1
    ):

        source_type = (
            "High-quality source"
            if result["trusted"]
            else "General web source"
        )

        title = result["title"]

        body = clean_text(
            result["body"]
        )

        url = result["url"]


        report += (
            f"### {i}. {title}\n\n"
        )

        report += (
            f"**Source Type:** {source_type}\n\n"
        )

        report += (
            f"**Information:** {body}\n\n"
        )

        report += (
            f"**URL:** {url}\n\n"
        )

        report += "---\n\n"


    return report


# ---------------------------------
# Research Agent
# ---------------------------------

def research_agent(topic: str):

    # ---------------------------------
    # Web Search
    # ---------------------------------

    search_results = web_search(topic)


    if not search_results:

        return (
            "## Research Result\n\n"
            "No reliable web search results were found."
        )


    # ---------------------------------
    # Prepare Web Information
    # ---------------------------------

    web_information = ""


    for i, result in enumerate(
        search_results,
        1
    ):

        source_type = (
            "High-quality source"
            if result["trusted"]
            else "General web source"
        )


        body = clean_text(
            result["body"]
        )


        # Limit source text
        body = body[:2500]


        web_information += f"""
Source {i}

Source Type:
{source_type}

Title:
{result['title']}

URL:
{result['url']}

Information:
{body}

"""


    # ---------------------------------
    # Research Prompt
    # ---------------------------------

    prompt = f"""
You are an AI Research Agent.

Research Topic:
{topic}

Use ONLY the web search information provided below.

WEB SEARCH INFORMATION:

{web_information}

Create a reliable and structured research report.

Use exactly these sections:

## 1. Overview

## 2. Key Points

## 3. Important Facts

## 4. Advantages

## 5. Challenges

## 6. Conclusion

## 7. Sources

Rules:

- Use only information provided in the web search results.
- Do not invent facts.
- Prefer high-quality sources.
- Give priority to government websites,
  universities, research organizations,
  medical organizations,
  and research papers.
- If information is insufficient, clearly say so.
- Keep the report concise but informative.
- Use Markdown headings and bullet points.
- In the Sources section include:
  Title: source title
  URL: source URL
"""


    # ---------------------------------
    # Gemini API
    # ---------------------------------

    try:

        response = client.models.generate_content(

            model="gemini-3.6-flash",

            contents=prompt
        )


        # ---------------------------------
        # Check Response
        # ---------------------------------

        if response and response.text:

            return response.text


        return (
            "## Research Result\n\n"
            "Gemini returned an empty response."
        )


    # ---------------------------------
    # Handle Gemini Error
    # ---------------------------------

    except Exception as e:

        error_text = str(e)

        lower_error = error_text.lower()


        # ---------------------------------
        # Rate Limit / Quota Error
        # ---------------------------------

        if (
            "429" in error_text
            or "resource_exhausted" in lower_error
            or "quota" in lower_error
            or "rate limit" in lower_error
            or "too many requests" in lower_error
        ):

            print(
                "Gemini API quota/rate limit exceeded."
            )


            # ---------------------------------
            # STEP 22 FALLBACK
            # ---------------------------------

            return create_fallback_report(
                topic,
                search_results
            )


        # ---------------------------------
        # API Key Error
        # ---------------------------------

        if (
            "api key" in lower_error
            or "api_key" in lower_error
            or "authentication" in lower_error
            or "permission" in lower_error
        ):

            return (
                "## ❌ Gemini API Authentication Error\n\n"

                "Gemini API could not authenticate your "
                "API key.\n\n"

                "Please check your GEMINI_API_KEY "
                "inside the .env file."
            )


        # ---------------------------------
        # Other Gemini Error
        # ---------------------------------

        print(
            "Gemini API error:",
            error_text
        )


        # Even for other Gemini errors,
        # show web search results instead
        return create_fallback_report(
            topic,
            search_results
        )