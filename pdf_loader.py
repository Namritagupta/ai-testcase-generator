  
from groq import Groq
from io import BytesIO
import streamlit as st
import json
import pandas as pd
from pypdf import PdfReader


client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.title("Namrita's AI Testcase generator")
st.text("WELCOME TO TESTCASE GENERATOR..... LET'S START")
st.spinner("Transcribing...")
requirement=st.text_area("Enter requirement")
pdf_uploaded=st.file_uploader("Upload File",type=["pdf"])  
col1,col2=st.columns(2)


#if pdf is uploaded
if pdf_uploaded is not None:
    reader=PdfReader(pdf_uploaded)
    for page in reader.pages:

        requirement += page.extract_text()
    st.subheader("Extracted Requirement")
    st.write(requirement)

#else simple generation  
if st.button("Generate test cases"):
    st.write("Generating test cases...")
    
    prompt = f"""
    You are a Senior Software engineer. 
            
             Then Generate testcases for the requirement only in json format.: {requirement}

             Instructions:
                - Return ONLY valid JSON.
                - Do NOT add explanations.
                - Do NOT add markdown.
                - Do NOT include ```json.
                - Response must be a JSON array.
                - Each object must contain all fields exactly as defined.

             Generate:
                1. Functional test cases
                2. Negative test cases
                3. Edge cases

             Return only valid JSON in this format:[
             {{
             "TestId": "TC001",
             "Scenario":"",
             "Expected Result":"",
             "Priority":"",
             "Cateogary": ""
             }}]"""
    response = client.chat.completions.create(
  model="llama-3.3-70b-versatile",
  messages=[
      {
          "role": "user",
          "content": prompt
      }
  ]
)
    content = response.choices[0].message.content

    # Clean markdown
    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    # Convert to JSON
    json_data = json.loads(content)

    
    #converting to dataframe
    df = pd.DataFrame(json_data)
    st.subheader("Generated Test Cases")
    st.dataframe(df)

#xlsx export
    output = BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Test Cases', index=False)

#reading and writing excel
    excel_data=output.getvalue()

    st.download_button(
        label="Download Excel",
        data=excel_data,
        file_name='test_cases.xlsx',
        mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )   


if st.button("Generate Playwrite testcases"):
    st.write("Generating test cases...")
    
    automation_prompt = f"""
        You are a Senior QA Automation Engineer.

        Generate Playwright TypeScript automation scripts for the following test cases.

        Rules:
            - Use Playwright with TypeScript
            - Add assertions
            - Add comments
            - Use best practices
            - Return ONLY code
            - Separate each testcase with horizontal line
            - Give test id starting with TC001 

"""
    playwright_response = client.chat.completions.create(
  model="llama-3.3-70b-versatile",
  messages=[
      {
          "role": "user",
          "content": automation_prompt
      }
  ]
)
    playwright_code = playwright_response.choices[0].message.content

    st.subheader("Generated Playwright Automation")

    st.code(playwright_code, language="typescript")

    st.download_button(
        label="Download Playwright Script",
        data=playwright_code,
        file_name="playwright_test.spec.ts",
        mime="text/plain"
    )

if st.button("Generate Selenium testcases"):
    st.write("Generating test cases...")
    
    automation_prompt = f"""
        You are a Senior QA Automation Engineer.

        Generate Selenium automation scripts for the following test cases.

        Rules:
            - Use Selenium with Java
            - Add assertions
            - Add comments
            - Use best practices
            - Return ONLY code
            - Separate each testcase with horizontal line
            - Give test id starting with TC001 

"""
    selenium_response = client.chat.completions.create(
  model="llama-3.3-70b-versatile",
  messages=[
      {
          "role": "user",
          "content": automation_prompt
      }
  ]
)
    selenium_code = selenium_response.choices[0].message.content

    st.subheader("Generated Selenium Automation")

    st.code(selenium_code, language="java")

    st.download_button(
        label="Download Selenium Script",
        data=selenium_code,
        file_name="Selenium.java",
        mime="text/plain"
    )

    