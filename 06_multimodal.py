"""06 - Multimodal (25:53): image input (assets/sample_image.png)."""

from base64 import b64encode

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage

load_dotenv()

# Needs a model that can SEE images. Free OpenRouter vision models timed out, so this uses
# Google's Gemini free tier directly (reads GOOGLE_API_KEY from .env).
model = init_chat_model('google_genai:gemini-3.5-flash-lite')

# --- Way 1: image from a URL (dict message) ---
message = {
    'role': 'user',
    'content': [  # a LIST of content blocks: text + image together
        {'type': 'text', 'text': 'Describe the contents of this image in one sentence.'},
        {'type': 'image', 'url': 'https://www.python.org/static/img/python-logo.png'},
    ],
}

response = model.invoke([message])
print('From URL:', response.text)


# --- Way 2: image from disk, encoded as base64 text (HumanMessage class) ---
# Small 80 KB copy: the 2.2 MB original took ~71s, small images are much faster
with open('assets/sample_image_small.jpg', 'rb') as f:  # 'rb' = read bytes
    image_base64 = b64encode(f.read()).decode()    # bytes -> base64 bytes -> string

message = HumanMessage(content=[
    {'type': 'text', 'text': 'Describe the contents of this image in one sentence.'},
    {'type': 'image', 'base64': image_base64, 'mime_type': 'image/jpeg'},
])

response = model.invoke([message])
print('\nFrom disk:', response.text)
