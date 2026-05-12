import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
load_dotenv()
hf_token = os.environ.get("HF_TOKEN")
if not hf_token:
    raise RuntimeError("HF_TOKEN environment variable not set. Add it to a .env file or your environment.")

client = InferenceClient(
    provider="auto",
    api_key=hf_token,
)

# output is a PIL.Image object
image = client.text_to_image(
    "Astronaut riding a horse",
    model="stabilityai/stable-diffusion-xl-base-1.0",
)
image.save("astronaut_horse.png")
print("Image saved successfully")
