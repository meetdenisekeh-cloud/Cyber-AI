# ============================================
# CYBER AI
# SMART SMS SPAM DETECTION SYSTEM
# Streamlit Application
# ============================================

import re
from urllib.parse import urlparse

import joblib
import pandas as pd
import streamlit as st


# ============================================
# 1. PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Cyber AI",
    page_icon="⏰",
    layout="centered"
)


# ============================================
# 2. LOAD TRAINED MACHINE-LEARNING PIPELINE
# ============================================

@st.cache_resource
def load_model():
    return joblib.load("messageguard_model.joblib")


try:
    model = load_model()

except Exception:
    st.error(
        "The trained model could not be loaded. "
        "Please check that messageguard_model.joblib "
        "is in the repository's root directory."
    )
    st.stop()


# ============================================
# 3. PREPROCESSING CONFIGURATION
# Matches the training notebook.
# ============================================

SHORTENED_DOMAINS = {
    "bit.ly", "tinyurl.com", "t.co",
    "goo.gl", "ow.ly", "is.gd",
    "buff.ly", "cutt.ly", "rebrand.ly"
}

URL_PATTERN = re.compile(
    r"(?i)\b(?:https?://|www\.)[^\s<>()]+"
)

EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)


# ============================================
# 4. EXTRACT URLS
# ============================================

def extract_urls(message):

    urls = URL_PATTERN.findall(message)

    return [
        url.rstrip(".,!?;:)]}")
        for url in urls
    ]


# ============================================
# 5. EXTRACT EMAIL ADDRESSES
# ============================================

def extract_emails(message):

    return EMAIL_PATTERN.findall(message)


# ============================================
# 6. CHECK FOR IP ADDRESSES IN URLS
# ============================================

def has_ip_address(url):

    cleaned_url = (
        url if "://" in url
        else "http://" + url
    )

    hostname = urlparse(cleaned_url).hostname

    if hostname is None:
        return 0

    return int(
        bool(
            re.fullmatch(
                r"(?:\d{1,3}\.){3}\d{1,3}",
                hostname
            )
        )
    )


# ============================================
# 7. CHECK FOR SHORTENED URLS
# ============================================

def has_shortened_url(urls):

    for url in urls:

        cleaned_url = (
            url if "://" in url
            else "http://" + url
        )

        hostname = urlparse(cleaned_url).hostname

        if hostname:

            hostname = hostname.lower()

            if hostname in SHORTENED_DOMAINS:
                return 1

    return 0


# ============================================
# 8. CLEAN MESSAGE TEXT
# ============================================

def preprocess_text(message):

    message = message.lower()

    message = EMAIL_PATTERN.sub(
        " EMAIL ",
        message
    )

    message = URL_PATTERN.sub(
        " URL ",
        message
    )

    message = re.sub(
        r"\s+",
        " ",
        message
    ).strip()

    return message


# ============================================
# 9. PREPARE MESSAGE FOR MODEL PREDICTION
# ============================================

def prepare_message(message):

    urls = extract_urls(message)

    emails = extract_emails(message)

    url_count = len(urls)

    email_count = len(emails)

    has_url = int(url_count > 0)

    has_email = int(email_count > 0)

    shortened_url = has_shortened_url(urls)

    url_has_ip = int(
        any(
            has_ip_address(url)
            for url in urls
        )
    )

    clean_message = preprocess_text(message)

    input_data = pd.DataFrame([{
        "clean_message": clean_message,
        "url_count": url_count,
        "email_count": email_count,
        "has_url": has_url,
        "has_email": has_email,
        "has_shortened_url": shortened_url,
        "url_has_ip": url_has_ip
    }])

    return input_data, urls, emails


# ============================================
# 10. SAMPLE TEST MESSAGES
# ============================================

sample_messages = {
    "Spam example": (
        "Congratulations! You have won a €100,000 prize. "
        "Call now to claim your reward!"
    ),

    "Legitimate message": (
        "Hey, are we still meeting tomorrow? "
        "Let me know what time works for you."
    ),

    "Message containing a shortened URL": (
        "Your account has been selected for a reward. "
        "Visit http://bit.ly/example to claim your prize."
    )
}


# ============================================
# 11. APPLICATION HEADER
# ============================================

st.title("⏰ Cyber AI")

st.subheader(
    "Smart SMS Spam Detection System"
)

st.write(
    """
    Cyber AI uses Natural Language Processing
    and Machine Learning to identify
    unwanted or suspicious SMS messages using past recordes.
    """
)

st.divider()


# ============================================
# 12. MESSAGE INPUT AND SAMPLE SELECTION
# ============================================

st.markdown("### Analyze an SMS Message")

selected_sample = st.selectbox(
    "Try a sample message:",
    options=[
        "Choose a sample...",
        *sample_messages.keys()
    ]
)

default_message = sample_messages.get(
    selected_sample,
    ""
)

message = st.text_area(
    "Paste or edit your message below:",
    value=default_message,
    height=170,
    placeholder=(
        "Enter an SMS message here..."
    ),
    max_chars=5000
)

st.caption(
    f"Characters entered: {len(message)}"
)

analyze_button = st.button(
    "🧠 Analyze Message",
    type="primary",
    use_container_width=True
)


# ============================================
# 13. CLASSIFICATION AND RESULTS
# ============================================

if analyze_button:

    if not message.strip():

        st.warning(
            "Please enter an SMS message before analyzing."
        )

    else:

        try:

            with st.spinner(
                "MessageGuard AI is analyzing your message..."
            ):

                input_data, urls, emails = prepare_message(
                    message
                )

                prediction = model.predict(input_data)[0]

            st.divider()

            st.markdown("### Analysis Result")

            if prediction == "spam":

                st.error(
                    "🚨 Potential SPAM Message"
                )

                st.write(
                    """
                    The model detected patterns associated
                    with spam or unwanted messages.

                    Be cautious before responding, clicking
                    links, or sharing personal information.
                    """
                )

            else:

                st.success(
                    "Dont Panic this Likely Legitimate Message"
                )

                st.write(
                    """
                    The model classified this message as
                    likely legitimate based on the patterns
                    it learned during training.
                    """
                )

            # ==================================
            # 14. MESSAGE INDICATORS
            # ==================================

            st.markdown("### Message Indicators")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "URLs detected",
                    len(urls)
                )

            with col2:

                st.metric(
                    "Email addresses detected",
                    len(emails)
                )

            if urls:

                st.markdown("**Detected URLs:**")

                for url in urls:
                    st.write(f"- {url}")

            if emails:

                st.markdown(
                    "**Detected email addresses:**"
                )

                for email in emails:
                    st.write(f"- {email}")

            # ==================================
            # 15. SAFETY NOTICE
            # ==================================

            st.divider()

            st.info(
                """
                **Important safety notice**

                This application provides an AI model
                and can be wrong.

                A message classified as HAM may still be
                fraudulent, and a message classified as SPAM
                may sometimes be legitimate.

                Cyber AI does not open links, verify
                website reputation, or guarantee that a
                message is safe.
                """
            )

        except Exception as error:

            st.error(
                "An error occurred while analyzing the message."
            )

            st.caption(
                f"Technical details: {error}"
            )


# ============================================
# 16. FOOTER
# ============================================

st.divider()

st.caption(
    "MessageGuard AI | NLP and Machine Learning"
)

st.caption(
    "SMS Spam Detection Capstone Project"
)
