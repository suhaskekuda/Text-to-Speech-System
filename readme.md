A lightweight, local **text-to-speech (TTS)** project built with **Kokoro** and **PyTorch**, designed for developers who want high-quality speech synthesis without relying on external APIs.

Runs on **macOS and Linux**, supports multilingual input, and can optionally leverage GPU acceleration via CUDA.


## Features

* Neural text-to-speech using Kokoro
* Clean audio output (`.wav`)
* Multilingual phoneme support via `espeak-ng`
* CPU and GPU (CUDA) execution
* Simple, hackable Python entry point


## Requirements

### System

* macOS or Linux
* Python **3.8+**
* `pip`
* `espeak-ng`

### Optional

* NVIDIA GPU with CUDA (Linux only)


## Dependencies

| Package     | Purpose                   |
| ----------- | ------------------------- |
| `kokoro`    | Core TTS engine           |
| `torch`     | Model inference           |
| `soundfile` | Audio file I/O            |
| `espeak-ng` | Text → phoneme conversion |


## Installation

### 1. Install system dependency

#### macOS

```bash
brew install espeak-ng
```

#### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install espeak-ng
```


### 2. Set up Python environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate
```


### 3. Install Python packages

```bash
pip install kokoro soundfile torch
```


## Usage

Run the text-to-speech pipeline:

```bash
python main.py
```

What happens under the hood:

1. Text is converted to phonemes using `espeak-ng`
2. Kokoro feeds phonemes into a neural model
3. PyTorch runs inference (CPU or GPU)
4. Audio is written to disk as a `.wav` file


## Development Notes

* Audio quality depends heavily on phoneme generation—`espeak-ng` is not optional.
* Long text inputs increase inference time significantly on CPU.
* The codebase is intentionally simple to encourage experimentation.

This project is a good base for:

* CLI tools
* Voice-enabled bots
* Offline narration systems
* Accessibility tools


## Common Issues

**`espeak-ng` not found**

* Make sure it’s installed and accessible in your PATH.

**Dependency conflicts**

* Use a virtual environment.


## License

MIT — do whatever you want, just don’t blame me if your computer starts talking back :).
