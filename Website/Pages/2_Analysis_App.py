import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from wordcloud import WordCloud,STOPWORDS
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Plotting Demo")

st.title("Analytics")

new_df = pd.read_csv('datas/data_viz1.csv')

feature_text = pickle.load(open('datas/feature_text.pkl', 'rb'))

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
# Heading Note
st.markdown(
    """
    ### Sector-wise Price per Square Foot Geomap
    - **Color** indicates price per square foot  
    - **Bubble size** represents the average built-up area  
    """
)

# Dropdown
property_type = st.selectbox(
    "Select Property Type",
    ["All", "Flat", "House"]
)


# Using Function
def filter1(property_type):
    
    filtered_df = new_df[new_df["property_type"] == property_type.lower()]
    
    # Group data
    group_df = filtered_df.groupby("sector")[[
        "price",
        "price_per_sqft",
        "built_up_area",
        "latitude",
        "longitude"
    ]].mean()



    fig = px.scatter_mapbox(group_df, lat="latitude", lon="longitude", color="price_per_sqft", size='built_up_area',
                    color_continuous_scale=px.colors.cyclical.IceFire, zoom=10,
                    mapbox_style="open-street-map", width = 1200, height = 700,
                            hover_name = group_df.index)

    st.plotly_chart(fig,use_container_width=True)





if property_type == "Flat":
    
    filter1(property_type)

elif property_type == 'House':

    filter1(property_type)

else:
    filtered_df = new_df
    # Group data
    group_df = filtered_df.groupby("sector")[[
        "price",
        "price_per_sqft",
        "built_up_area",
        "latitude",
        "longitude"
    ]].mean()




    fig = px.scatter_mapbox(group_df, lat="latitude", lon="longitude", color="price_per_sqft", size='built_up_area',
                    color_continuous_scale=px.colors.cyclical.IceFire, zoom=10,
                    mapbox_style="open-street-map", width = 1200, height = 700,
                            hover_name = group_df.index)

    st.plotly_chart(fig,use_container_width=True)



# --------------------------------------------------------------------------------------------------------------------------------------------------------------

# Heading Note
st.markdown(
    """
    ### Word Cloud
    - Shows the most frequent features in the selected sector
    - Word size represents frequency
    """
)



# Dropdown
sectors = st.selectbox(
    "Select Sectors",
    new_df['sector'].unique()
)


# Filter data
if sectors == "All":
    filtered_df = new_df
else:
    filtered_df = new_df[new_df["sector"] == sectors]


stopwords = STOPWORDS.union({'s'})

wordcloud = WordCloud(
    width=800,
    height=800,
    background_color='white',
    stopwords=stopwords,
    min_font_size=10
).generate(feature_text)

fig, ax = plt.subplots(figsize=(8, 8))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")

st.pyplot(fig)


# -------------------------------------------------------------------------------------------------------------------------------------------------------------

# Heading Note
st.markdown(
    """
    ### Area vs Price
    - Each point represents a property
    - Helps identify pricing trends based on area
    """
)

# Dropdown

property_types = st.selectbox("Select Property",["All", "Flat", "House"])

if property_types == 'Flat':
    
    fig1 = px.scatter(new_df[new_df["property_type"] == 'flat'],  x="built_up_area", y="price", color="bedroom", title="Area Vs Price")

    st.plotly_chart(fig1,use_container_width=True)


elif property_types == 'House':
    
    fig1 = px.scatter(new_df[new_df["property_type"] == 'house'],  x="built_up_area", y="price", color="bedroom", title="Area Vs Price")

    st.plotly_chart(fig1,use_container_width=True)


else:
    
    fig1 = px.scatter(new_df,  x="built_up_area", y="price", color="bedroom", title="Area Vs Price")

    st.plotly_chart(fig1,use_container_width=True)



# -------------------------------------------------------------------------------------------------------------------------------------------------------------

# Heading Note
st.markdown(
    """
    ### Age Possession by Property Type
    - Compares property age categories across Property Type
    - Helps identify newer and older developments
    """
)


# Dropdown

property_type1 = st.selectbox("Choose Property",["Flat", "House"])


if property_type1 == 'Flat':
    
    filtered_df = new_df[new_df["property_type"] == 'flat']
    age_poss = filtered_df['age_possession'].value_counts().reset_index()
    age_poss.columns = ['age_possession', 'count']

    fig2 = px.pie(
        age_poss,
        values='count',
        names='age_possession',
        title='Age Possession Distribution'
    )

    st.plotly_chart(fig2,use_container_width=True)

else:
    
    filtered_df = new_df[new_df["property_type"] == 'house']
    age_poss = filtered_df['age_possession'].value_counts().reset_index()
    age_poss.columns = ['age_possession', 'count']

    fig2 = px.pie(
        age_poss,
        values='count',
        names='age_possession',
        title='Age Possession Distribution'
    )

    st.plotly_chart(fig2,use_container_width=True)


# -------------------------------------------------------------------------------------------------------------------------------------------------------------

# Heading Note
st.markdown(
    """
    ### BHK Pie Chart
    """
)

sector_options = new_df['sector'].unique().tolist()
sector_options.insert(0,'Overall')


selected_sector = st.selectbox('Select Sector', sector_options)

if selected_sector == 'Overall':
    
    fig3 = px.pie(new_df, names='bedroom')

    st.plotly_chart(fig3, use_container_width=True)

else :
    fig3 = px.pie(new_df[new_df['sector'] == selected_sector], names='bedroom')

    st.plotly_chart(fig3, use_container_width=True)
    
    
# -------------------------------------------------------------------------------------------------------------------------------------------------------------

# Heading Note
st.markdown(
    """
    ### Side by Side BHK Price Comparsion
    """
)

fig4 = px.box(new_df[new_df['bedroom'] <=4], x= 'bedroom', y='price', title='BHK Price Range')

st.plotly_chart(fig4, use_container_width=True)


# -------------------------------------------------------------------------------------------------------------------------------------------------------------

# Heading Note
st.markdown(
    """
    ### Side by Side Distplot for Property Type
    """
)

fig5 = plt.figure(figsize=(10, 4))

sns.distplot(new_df[new_df['property_type'] == 'house']['price'], label= 'House')
sns.distplot(new_df[new_df['property_type'] == 'flat']['price'], label= 'Flat')
plt.legend()

st.pyplot(fig5)