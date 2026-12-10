import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import gradio as gr
load_dotenv()
GEMINI_API_KEY = os.getenv("YOUR_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

languages = {
    "Hindi": "Translate the given sentence into Hindi.",
    "Telugu": "Translate the given sentence into Telugu.",
    "French": "Translate the given sentence into French."
}

def language_translator(question, language):
    system_prompt = languages[language]
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000
        ),
        contents=question
    )
    return response.text

demo = gr.Interface(
    fn = language_translator,
    inputs = [
        gr.Textbox(label="Question",lines=4,placeholder="Write your sentence...."),
        gr.Radio(choices=list(languages.keys()),value="Hindi",label="Language")
    ],
    outputs = gr.Textbox(lines=10,label="Answer"),
    title = "Language Translator",
    description = "ask your question"
)
demo.launch(server_name="127.0.0.1", server_port=3000, debug=True)