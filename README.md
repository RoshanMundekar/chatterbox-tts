# YT-Agent

YT-Agent is an AI-powered tool for generating educational YouTube videos. It leverages Large Language Models (LLMs) for content planning, Manim for mathematical animations, and Text-to-Speech (TTS) for voice-overs to create engaging, automated video content.

## Features

- **Content Planning**: Uses LLMs to structure educational topics into digestible sections.
- **Scene Planning**: Generates narrative descriptions for video scenes.
- **Voice-Over Generation**: Creates audio files from narrations using TTS.
- **Animation Rendering**: Produces Manim-based animations for visual explanations.
- **Workflow Automation**: Built on a custom flow framework for seamless execution.

## Requirements

- Python 3.8+
- Groq API key (for LLM interactions)
- Manim (for animations)
- Chatterbox TTS (for voice generation)
- PyTorch and Torchaudio (for audio processing)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd yt-agent
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Create a `.env` file in the root directory.
   - Add your Groq API key:
     ```
     GROQ_API_KEY=your_api_key_here
     ```

## Usage

1. Run the main script:
   ```bash
   python main.py
   ```

2. Enter a video topic when prompted.

3. The tool will:
   - Generate a content outline.
   - Plan scenes with narrations.
   - Create voice-over audio.
   - Render Manim animations.
   - Assemble the final video.

## Project Structure

- `main.py`: Entry point of the application.
- `flow.py`: Defines the workflow using PocketFlow.
- `nodes.py`: Contains the workflow nodes for different stages.
- `prompts.py`: LLM prompts for content generation.
- `utils.py`: Utility functions for LLM calls, JSON parsing, etc.
- `generated_video.py`: Handles video generation logic.
- `medias/`: Directory for generated media files (images, videos, texts).
- `audio/`: Directory for generated audio files.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

This project is licensed under the MIT License.
