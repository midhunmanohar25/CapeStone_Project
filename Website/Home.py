import streamlit as st

st.set_page_config(
    page_title="Gurgaon Property Intelligence Platform",
    page_icon="🏙️",
    layout="wide"
)

# Title
st.markdown("# 🏙️ Gurgaon Property Intelligence Platform")

st.markdown(
    """
    Welcome to the **Gurgaon Property Intelligence Platform**, a smart real estate analytics application designed to help users make **informed property decisions** in Gurgaon city.

    This platform leverages **machine learning**, **data analysis**, and **recommendation systems** to deliver accurate **property price predictions**, deep **market insights**, and **personalized property recommendations**.
    """
)

st.info("👈 Use the sidebar to navigate between prediction, analysis, and recommendation modules.")

st.divider()

# Market Analysis Section
st.markdown(
    """
    ## 🔮 Property Price Prediction

    Finding the right price for your dream property is now easier than ever.  
    In the **Price Prediction** section, users can estimate the expected property price in **Gurgaon** by providing key details such as:

    - Property type and preferred sector  
    - Number of bedrooms, bathrooms, and balconies  
    - Built-up area  
    - Availability of servant room and store room  
    - Furnishing type, luxury category, and floor category  

    Based on these inputs, our predictive model calculates an **estimated market price**, helping buyers and investors understand realistic property valuations.
    """
)

st.info("📌 Fill in property attributes to get an AI-powered price estimate.")

st.divider()

# Market Analysis Section
st.markdown(
    """
    ## 📊 Market Analysis App

    The **Analysis App** offers in-depth insights into Gurgaon’s real estate market through interactive visualizations, including:

    - Sector-wise **Price per Square Foot Geomap**
    - Most frequent property features in selected sectors
    - **Area vs Price** relationship analysis
    - **Age of possession** by property type
    - **BHK distribution** pie charts
    - Side-by-side **BHK price comparisons**
    - Property-type-based **distribution plots**

    These analytics help users explore trends, compare options, and understand market behavior across different sectors.
    """
)

st.info("📈 Analyze trends, compare sectors, and understand pricing patterns.")

st.divider()

# Recommendation System Section
st.markdown(
    """
    ## 🧭 Smart Recommendation System

    The **Recommendation System** enhances user decision-making in two powerful ways:

    **📍 Location-Based Recommendations**  
    Select a popular area in Gurgaon to discover **nearby properties** with similar characteristics.

    **🏢 Property-Based Recommendations**  
    Choose a specific property to get recommendations for **similar apartments**, allowing users to compare and explore better alternatives.
    """
)

st.info("🤝 Get personalized property suggestions based on location or property similarity.")

st.markdown(
    """
    ✨ Whether you are a **home buyer**, **investor**, or **real estate enthusiast**, this platform provides a comprehensive and **data-driven approach** to understanding Gurgaon’s property market.
    """
)

st.sidebar.success("👈 Select a module from the sidebar")
