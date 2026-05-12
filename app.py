import os
import io
import base64
from flask import Flask, render_template, request, jsonify
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

hf_token = os.environ.get("HF_TOKEN")
if not hf_token:
    raise RuntimeError("HF_TOKEN environment variable not set. Add it to a .env file or your environment.")

client = InferenceClient(provider="auto", api_key=hf_token)

app = Flask(__name__)


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    """Generate an image based on the prompt."""
    try:
        data = request.json
        prompt = data.get('prompt', '').strip()
        model = data.get('model', 'stabilityai/stable-diffusion-xl-base-1.0')
        
        if not prompt:
            return jsonify({'error': 'Prompt is required'}), 400
        
        # Generate image using Hugging Face Inference API
        image = client.text_to_image(prompt, model=model)
        
        # Convert PIL image to base64 for embedding in HTML
        img_io = io.BytesIO()
        image.save(img_io, 'PNG')
        img_io.seek(0)
        img_base64 = base64.b64encode(img_io.getvalue()).decode()
        
        return jsonify({
            'success': True,
            'image': f'data:image/png;base64,{img_base64}',
            'prompt': prompt
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=7860)
