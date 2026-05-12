# 🎨 AI Image Generator - Flask Web App

A Flask web application that generates images from text prompts using Hugging Face's Stable Diffusion model.

## Features

- **Text-to-Image Generation**: Convert any text prompt into an AI-generated image
- **Modern Web UI**: Clean, responsive interface with real-time generation feedback
- **Download Images**: Save generated images directly to your device
- **Model Selection**: Uses Stable Diffusion XL for high-quality image generation

## Prerequisites

- Python 3.8+
- A Hugging Face API token (get one at [huggingface.co](https://huggingface.co))

## Installation

1. **Clone and navigate to the project**:
   ```bash
   cd image-generator
   ```

2. **Create and activate virtual environment** (if not already done):
   ```bash
   python -m venv env
   env\Scripts\activate  # On Windows
   source env/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root and add your Hugging Face token:
   ```
   HF_TOKEN=your_huggingface_token_here
   ```

## Running the App

1. **Activate the virtual environment** (if not already active):
   ```bash
   env\Scripts\activate  # On Windows
   source env/bin/activate  # On macOS/Linux
   ```

2. **Start the Flask server**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://127.0.0.1:7860
   ```

4. **Generate images**:
   - Enter your text prompt in the textarea
   - Click "Generate"
   - Wait for the image to be generated
   - Download the image or try another prompt

## Project Structure

```
image-generator/
├── app.py                      # Flask application
├── image_gen.py               # Legacy standalone script
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not in git)
├── .gitignore                 # Git ignore rules
├── templates/
│   └── index.html            # Web UI template
├── static/
│   └── generated/            # Generated images storage
└── env/                       # Virtual environment
```

## API Endpoints

### GET `/`
Returns the main HTML page.

### POST `/generate`
Generates an image from a text prompt.

**Request body**:
```json
{
  "prompt": "Astronaut riding a horse in a futuristic city",
  "model": "stabilityai/stable-diffusion-xl-base-1.0"
}
```

**Response**:
```json
{
  "success": true,
  "image": "data:image/png;base64,...",
  "prompt": "Astronaut riding a horse in a futuristic city"
}
```

## Dependencies

- **Flask** - Web framework
- **huggingface-hub** - Hugging Face API client
- **python-dotenv** - Environment variable management
- **Pillow** - Image processing

## Troubleshooting

### ModuleNotFoundError: No module named 'huggingface_hub'
Ensure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### HF_TOKEN environment variable not set
Make sure you have a `.env` file with your Hugging Face token:
```
HF_TOKEN=hf_xxxxxxxxxxxxx
```

### Port already in use
If port 7860 is already in use, you can modify the port in `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=8000)  # Use port 8000 instead
```

## License

This project is provided as-is for educational and personal use.

## Notes

- Image generation may take 30-60 seconds depending on server load
- Generated images are stored in memory and embedded as base64 in the response
- For production use, consider adding request rate limiting, caching, and persistent storage

---

**Enjoy creating images with AI!** 🚀
