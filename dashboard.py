import streamlit as st
import plotly.graph_objects as go
from modules.password_checker import check_password_strength
from modules.phishing_checker import check_phishing

# ==================================
# PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="Privacy Guardian",
    page_icon="🛡️",
    layout="wide"
)

# ==================================
# DARK THEME
# ==================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

[data-testid="stSidebar"] {
    background-color: #111c30;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

div[data-testid="stMetric"] {
    background-color: #17243a;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263b59;
}

.stButton > button,
.stDownloadButton > button {
    background-color: #00bfa6;
    color: white;
    border-radius: 10px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# ==================================
# SESSION STATE
# ==================================

if "assessment_done" not in st.session_state:
    st.session_state.assessment_done = False

if "score" not in st.session_state:
    st.session_state.score = 0


# ==================================
# SIDEBAR NAVIGATION
# ==================================


st.sidebar.title("🛡️ Privacy Guardian")

st.sidebar.write("Personal Security Center")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Privacy Assessment",
        "Password Security",
        "Phishing Detection",
        "Recommendations",
        "About"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Protect your digital privacy."
)


# ==================================
# PAGE 1: DASHBOARD
# ==================================

if page == "Dashboard":

    st.title("🛡️ Privacy Guardian")

    st.subheader(
        "Your Personal Privacy Protection Center"
    )

    st.write(
        "Check your privacy habits and learn "
        "how to protect your online accounts."
    )

    st.divider()

    st.header("📊 Dashboard Overview")

    if st.session_state.assessment_done:

        score = st.session_state.score

        if score == 0:
            status = "Excellent"
        elif score == 1:
            status = "Moderate"
        elif score == 2:
            status = "High Risk"
        else:
            status = "Very High Risk"

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🛡️ Risk Score",
            f"{score}/3"
        )

        col2.metric(
            "✅ Good Habits",
            f"{3-score}/3"
        )

        col3.metric(
            "🔍 Privacy Status",
            status
        )

        st.write("### Privacy Risk Overview")

        st.progress(score / 3)

    else:

        st.info(
            "Complete your Privacy Assessment "
            "to view your privacy score."
        )

    st.divider()

    st.header("💡 Daily Privacy Tips")

    tips = [
        "🔐 Enable Two-Factor Authentication.",
        "🔑 Use unique passwords for different accounts.",
        "🌐 Avoid sharing personal information publicly.",
        "⚙️ Review your account privacy settings.",
        "🔗 Check suspicious links before opening them."
    ]

    for tip in tips:
        st.info(tip)


# ==================================
# PAGE 2: PRIVACY ASSESSMENT
# ==================================

elif page == "Privacy Assessment":

    st.title("🔍 Privacy Assessment")

    st.write(
        "Answer the following questions "
        "to evaluate your privacy habits."
    )

    with st.form("privacy_assessment"):

        q1 = st.radio(
            "1. Do you use Two-Factor Authentication?",
            ["Yes", "No"]
        )

        q2 = st.radio(
            "2. Do you use different passwords "
            "for different accounts?",
            ["Yes", "No"]
        )

        q3 = st.radio(
            "3. Do you regularly check your "
            "social media privacy settings?",
            ["Yes", "No"]
        )

        submitted = st.form_submit_button(
            "Calculate My Privacy Score"
        )

    if submitted:

        score = 0

        if q1 == "No":
            score += 1

        if q2 == "No":
            score += 1

        if q3 == "No":
            score += 1

        st.session_state.score = score

        st.session_state.saved_q1 = q1
        st.session_state.saved_q2 = q2
        st.session_state.saved_q3 = q3

        st.session_state.assessment_done = True

    # DISPLAY RESULTS

    if st.session_state.assessment_done:

        score = st.session_state.score

        st.success(
            "Your assessment is completed!"
        )

        st.header("📊 Your Privacy Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🛡️ Risk Score",
            f"{score}/3"
        )

        col2.metric(
            "✅ Good Habits",
            f"{3-score}/3"
        )

        if score == 0:
            status = "Excellent"
        elif score == 1:
            status = "Moderate"
        elif score == 2:
            status = "High Risk"
        else:
            status = "Very High Risk"

        col3.metric(
            "🔍 Privacy Status",
            status
        )

        # RISK GAUGE

        fig = go.Figure(
            go.Indicator(

                mode="gauge+number",

                value=score,

                title={
                    "text": "Privacy Risk Score"
                },

                gauge={

                    "axis": {
                        "range": [0, 3]
                    },

                    "steps": [

                        {
                            "range": [0, 1],
                            "color": "green"
                        },

                        {
                            "range": [1, 2],
                            "color": "orange"
                        },

                        {
                            "range": [2, 3],
                            "color": "red"
                        }

                    ]

                }

            )
        )

        fig.update_layout(

            paper_bgcolor="#0b1120",

            font={
                "color": "white"
            },

            height=300

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # RISK CLASSIFICATION

        if score == 0:

            st.success("Low Privacy Risk")

        elif score == 1:

            st.info("Moderate Privacy Risk")

        elif score == 2:

            st.warning("High Privacy Risk")

        else:

            st.error("Very High Privacy Risk")

        st.caption(
            "Educational assessment only. "
            "Results are based on three self-reported answers."
        )

        # GENERATE REPORT

        report = f"""
PRIVACY GUARDIAN
================================

PRIVACY ASSESSMENT REPORT

Privacy Risk Score: {score}/3

Two-Factor Authentication:
{st.session_state.saved_q1}

Different Passwords:
{st.session_state.saved_q2}

Social Media Privacy Settings:
{st.session_state.saved_q3}

PRIVACY RECOMMENDATIONS:
"""

        if st.session_state.saved_q1 == "No":

            report += (
                "\n- Enable Two-Factor Authentication."
            )

        if st.session_state.saved_q2 == "No":

            report += (
                "\n- Use unique passwords for every account."
            )

        if st.session_state.saved_q3 == "No":

            report += (
                "\n- Review your social media privacy settings."
            )

        if score == 0:

            report += (
                "\n- Excellent! Maintain your privacy habits."
            )

        report += (
            "\n\nEducational self-assessment only."
        )

        st.download_button(

            label="📥 Download My Privacy Report",

            data=report,

            file_name="Privacy_Guardian_Report.txt",

            mime="text/plain"

        )


# ==================================
# PAGE 3: PASSWORD SECURITY
# ==================================

elif page == "Password Security":

    st.title("🔑 Password Security Checker")

    st.write(
        "Check whether a sample password meets "
        "basic password security requirements."
    )

    password = st.text_input(

        "Enter a sample password",

        type="password",

        help="Do not enter your actual account password."

    )

    if st.button("Check Password Strength"):

        if not password:

            st.warning(
                "Please enter a sample password."
            )

        else:

            results, strength = check_password_strength(
                password
            )

            st.subheader("Password Analysis")

            for check, status in results.items():

                if status:

                    st.success(
                        f"✅ {check.replace('_', ' ').title()}: Passed"
                    )

                else:

                    st.error(
                        f"❌ {check.replace('_', ' ').title()}: Failed"
                    )

            st.divider()

            st.subheader("Password Strength")

            if strength == "Strong":

                st.success(
                    "Your password meets all five basic checks!"
                )

            elif strength == "Moderate":

                st.warning(
                    "Your password needs improvement."
                )

            else:

                st.error(
                    "Your password is weak. Improve it."
                )

            st.caption(
                "This is a basic educational checker, "
                "not a guarantee of password security."
            )

elif page == "Phishing Detection":

    st.title("🎣 Phishing Detection")

    st.write(
        "Check suspicious messages and URLs for common phishing indicators."
    )

    message = st.text_area(
        "Enter a message or website URL to check:"
    )

    if st.button("🔍 Scan Message"):

        if message.strip():

            results, status = check_phishing(message)

            if status == "Suspicious":
                st.error("⚠️ Suspicious indicators detected!")

                for result in results:
                    st.warning(result)

            else:
                st.success("No common phishing indicators detected.")

        else:
            st.warning("Please enter a message or URL.")



# ==================================
# PAGE 4: RECOMMENDATIONS
# ==================================

elif page == "Recommendations":

    st.title("💡 Security Recommendations")

    if st.session_state.assessment_done:

        if st.session_state.saved_q1 == "No":

            st.warning(
                "🔐 Enable Two-Factor Authentication."
            )

        if st.session_state.saved_q2 == "No":

            st.warning(
                "🔑 Use a unique password for every account."
            )

        if st.session_state.saved_q3 == "No":

            st.warning(
                "⚙️ Review your social media privacy settings."
            )

        if st.session_state.score == 0:

            st.success(
                "Excellent! Maintain your privacy habits."
            )

    else:

        st.info(
            "Complete your Privacy Assessment "
            "to receive personalized recommendations."
        )


# ==================================
# PAGE 5: ABOUT
# ==================================

elif page == "About":

    st.title("ℹ️ About Privacy Guardian")

    st.write(
        "Privacy Guardian is a beginner-friendly "
        "cybersecurity awareness project."
    )

    st.subheader("🎯 Project Objective")

    st.write(
        "To help users understand their online "
        "privacy habits and improve their account security."
    )

    st.subheader("🛠️ Technologies Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Plotly")
    st.write("• Regular Expressions")
    st.write("• CSS")

    st.subheader("✨ Main Features")

    st.write("• Privacy Risk Assessment")
    st.write("• Password Strength Checker")
    st.write("• Personalized Recommendations")
    st.write("• Privacy Report Generation")

    st.caption(
        "Privacy Guardian is an educational project."
    )
