
import streamlit as st # import the functions to design the interface
from dotenv import load_dotenv
load_dotenv() # instantiating the constructor to access the api key from .env file

import google.generativeai as genai # to access the models

import os

from PIL import Image # pillow is used to load,save and convert the format and manipulate the image

import warnings
from warnings import filterwarnings


st.set_page_config(
    page_title="Structural Defect Analysis Using AI",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 AI Assistant for :green[Structural Defect Analysis]")

st.header("🔍 Prototype for Automated Structural Defect Analysis")

st.subheader(
    "Developed a web-based app using Streamlit that allows users to upload images of building structures and analyze defects using a Gemini model.",
    divider=True
)

with st.expander("About the Application"):
    st.markdown("""
    This application is designed to detect structural defects in images of buildings, such as cracks and misalignments, using an AI-based system.

    ### Key Features:
    - **Defect Detection**
    - **Recommendations for Repair**
    - **Automated Report Generation**
    """)
    
st.subheader('Upload the image ⬆️')
input_image=st.file_uploader('Click here',type=['png','jpg','jpeg'])

img=''

if input_image:
    img=Image.open(input_image).convert('RGB')
    st.image(img,caption='Uploaded Successfully ✅')
    
prompt=f'''
Act as a structural and civil engineer and provide precise insights in clear bullet points (maximum of 3 points per question) for the following:

1. Identify whether there are any structural defects in the image, such as cracks, bends, damages, or misalignments.

2. Estimate the probability of the detected defect.

3. Determine the severity level of the defect (Minor, Moderate, or Major).

4. Explain the possible causes of the defect, considering material failure, environmental factors, or structural issues.

5. Specify whether the defect can be repaired. If not, indicate whether replacement is required.

6. Suggest appropriate remedies or repair methods for the defect.

7. Assess whether the defect could impact surrounding structures and provide a probability for such damage.

8. Indicate whether monitoring is required after repair or replacement.

9. Provide an estimated cost range for repair or replacement in Indian Rupees (INR).

10. Summarize the key insights.

If the uploaded image is not related to structural analysis, respond with:
"The uploaded image is not valid for structural defect analysis."

'''

key = os.getenv('GOOGLE_API_KEY')

genai.configure(api_key=key)

def generate_results(prompt, img):
    model = genai.GenerativeModel('gemini-2.5-flash')
    #'gemini-1.5-pro', 'gemini-1.5-flash', 'gemini-2.0-pro', 'gemini-2.0-flash'

    results = model.generate_content(f'''Using the given prompt {prompt},
    analyze the given image {img} and
    generate the results based on the prompt''')

    return results.text


submit = st.button('Analyze the defect🧠')

if submit:
    with st.spinner('Analyzing.....🤔'):
        response = generate_results(prompt, img)

    st.markdown("### :green[Results🎯]")
    st.write(response)