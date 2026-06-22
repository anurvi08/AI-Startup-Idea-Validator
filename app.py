import streamlit as st 

st.set_page_config(
    page_title="AI Startup Idea Validator",
    page_icon="🚀",
    layout="wide"
)

# Custom UI
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
}

.hero {
    padding: 25px;
    border-radius: 15px;
    background: linear-gradient(90deg, #4F46E5, #7C3AED);
    color: white;
    text-align: center;
    margin-bottom: 20px;
}

.section-box {
    padding: 15px;
    border-radius: 10px;
    background-color: #1E293B;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 AI Startup Idea Validator")

st.markdown("""
<div class="hero">
<h2>Validate Your Startup Before You Build It</h2>
<p>Market Analysis • SWOT Analysis • Investor Readiness • Business Recommendations</p>
</div>
""", unsafe_allow_html=True)

startup_name = st.text_input("Startup Name")

industry = st.selectbox(
    "Industry",
    [
        "Technology",
        "Education",
        "Healthcare",
        "Finance",
        "Food & Delivery",
        "E-Commerce",
        "AI & Machine Learning",
        "Other"
    ]
)

target_audience = st.text_input("Target Audience")

idea = st.text_area(
    "Describe Your Startup Idea"
)

if st.button("🚀 Validate Startup Idea"):

    score = 50

    if len(idea) > 100:
        score += 15

    if industry in [
        "Technology",
        "AI & Machine Learning",
        "Healthcare"
    ]:
        score += 15

    if target_audience:
        score += 10

    if score > 100:
        score = 100

    if score >= 80:
        market = "High"
        competition = "Medium"
        risk = "Moderate"

    elif score >= 65:
        market = "Moderate"
        competition = "High"
        risk = "Moderate"

    else:
        market = "Low"
        competition = "High"
        risk = "High"

    st.header("📊 Startup Evaluation")

    col1, col2, col3 = st.columns(3)

    col1.metric("Startup Score", f"{score}/100")
    col2.metric("Market Potential", market)
    col3.metric("Risk Level", risk)

    st.write(f"**Competition Level:** {competition}")

    st.header("💡 SWOT Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.success("""
### Strengths
• Innovative concept

• Potential customer demand

• Scalability opportunities
""")

        st.info("""
### Opportunities
• Growing digital adoption

• Expansion into new markets

• Strategic partnerships
""")

    with col2:
        st.warning("""
### Weaknesses
• Requires market validation

• Resource dependency

• Funding challenges
""")

        st.error("""
### Threats
• Existing competitors

• Market uncertainty

• Changing customer behavior
""")

    st.header("📈 Investor Readiness")

    investor_score = min(score + 5, 100)

    st.progress(investor_score / 100)

    st.metric(
        "Investor Readiness Score",
        f"{investor_score}/100"
    )

    st.header("🚀 Startup Health Meter")

    health = score

    st.progress(health / 100)

    st.write(f"Overall Startup Health: {health}%")

    st.header("💰 Suggested Revenue Models")

    revenue_models = [
        "Subscription Model",
        "Freemium Model",
        "Commission Based Revenue",
        "Enterprise Partnerships"
    ]

    for model in revenue_models:
        st.write("✅", model)

    st.header("🏆 Competitor Analysis")

    competitors = [
        "Market Leaders",
        "Emerging Startups",
        "Established Industry Players"
    ]

    for comp in competitors:
        st.write("•", comp)

    st.header("🤖 AI Recommendation")

    if score >= 80:
        recommendation = (
            "The startup idea shows strong potential. "
            "Build an MVP and validate it with real users."
        )
        st.success(recommendation)

    elif score >= 65:
        recommendation = (
            "The idea has promise but requires stronger differentiation."
        )
        st.warning(recommendation)

    else:
        recommendation = (
            "The idea needs significant refinement before launch."
        )
        st.error(recommendation)

    report = f"""
AI STARTUP IDEA VALIDATION REPORT

Startup Name: {startup_name}

Industry: {industry}

Target Audience: {target_audience}

Startup Score: {score}/100

Market Potential: {market}

Competition Level: {competition}

Risk Level: {risk}

Investor Readiness Score: {investor_score}/100

Startup Health: {health}%

Suggested Revenue Models:
- Subscription Model
- Freemium Model
- Commission Based Revenue
- Enterprise Partnerships

Recommendation:
{recommendation}
"""

    st.download_button(
        "📄 Download Full Report",
        report,
        file_name="startup_validation_report.txt",
        mime="text/plain"
    )   


