# EchoClip — Wearable Speech Recognition Glasses

![Python](https://img.shields.io/badge/Python-3-blue)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-Zero_2_W-red)
![Vosk](https://img.shields.io/badge/Vosk-Speech_Recognition-green)
![Status](https://img.shields.io/badge/Status-Experimental_Prototype-orange)

## Project Overview

EchoClip is an experimental wearable assistive technology project designed to explore real-time speech transcription for individuals who are deaf or hard of hearing.

The proposed device uses a Raspberry Pi Zero 2 W, microphone, and transparent OLED display to convert spoken language into readable captions within the user's field of vision.

The project focuses on affordable, standalone assistive technology capable of processing speech locally without relying on an internet connection or smartphone.

## Project Objectives

- Develop an affordable wearable captioning device.
- Implement offline speech-to-text processing.
- Explore embedded computing and hardware-software integration.
- Investigate transparent display technology.
- Minimize dependence on external devices and cloud services.

## Development Status

### Implemented

- Python-based speech recognition program.
- Microphone audio capture.
- Offline speech recognition using Vosk.
- Speech transcription displayed in the terminal.
- Raspberry Pi configuration and software environment testing.

### Explored

- Transparent OLED display connectivity.
- Raspberry Pi GPIO interfaces.
- Hardware compatibility and component integration.
- Embedded computing constraints.
- Wearable device design.

### Future Development

- Display recognized speech on the transparent OLED.
- Optimize transcription latency and accuracy.
- Integrate a portable power supply.
- Develop a compact wearable enclosure.
- Conduct usability and accessibility testing.

The speech recognition component was implemented as a proof of concept. Full integration into functional wearable glasses was not completed.

## Proposed System Architecture

    Microphone
        |
        v
    Raspberry Pi Zero 2 W
        |
        v
    PyAudio Audio Capture
        |
        v
    Vosk Speech Recognition
        |
        v
    Recognized Text
        |
        +-- Terminal Output (Implemented)
        |
        +-- Transparent OLED (Proposed)

## Hardware

| Component | Purpose |
|---|---|
| Raspberry Pi Zero 2 W | Embedded computing platform |
| Microphone | Captures spoken audio |
| Waveshare 1.51-inch Transparent OLED | Intended caption display |
| MicroSD Card | Operating system and software storage |
| GPIO Jumper Wires | Hardware connectivity |
| Glasses Frame | Proposed wearable mounting platform |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Speech recognition program |
| Vosk | Offline speech-to-text processing |
| PyAudio | Microphone input and audio streaming |
| JSON | Processing recognition results |
| Raspberry Pi OS | Embedded operating environment |
| GPIO | Hardware connectivity |

## Speech Recognition Implementation

The speech recognition component captures microphone input as a 16 kHz mono audio stream.

Audio data is processed locally using the lightweight Vosk English speech recognition model. Recognition results are decoded from JSON and displayed as readable text in the terminal.

This implementation serves as the foundation for the proposed wearable captioning system.

## Running the Speech Recognition Prototype

### Install Dependencies

    sudo apt update
    sudo apt install python3-venv python3-dev portaudio19-dev

Create a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install Python dependencies:

    pip install -r requirements.txt

### Download the Speech Recognition Model

Download the lightweight English model,
vosk-model-small-en-us-0.15, from:

https://alphacephei.com/vosk/models

Extract the model into the project directory.

### Run the Program

Connect a compatible microphone and execute:

    python3 test_speech.py

Recognized speech will appear in the terminal.

Press Ctrl+C to stop the program.

Note: These instructions describe the reconstructed
speech recognition implementation. Hardware and
operating system configurations may vary.

## Engineering Challenges

- Configuring speech recognition dependencies on embedded hardware.
- Managing speech recognition model installation and file paths.
- Establishing reliable microphone input.
- Investigating transparent OLED connectivity.
- Balancing computational requirements with limited embedded hardware resources.
- Designing a compact and practical wearable form factor.

## Limitations

- The wearable device was not fully assembled.
- Speech transcription was demonstrated through terminal output rather than the transparent display.
- Transcription accuracy and latency were not formally benchmarked.
- Battery life and wearable usability were not evaluated.

## Skills Developed

- Python programming
- Embedded computing
- Linux system configuration
- Offline speech recognition
- Audio processing
- Hardware-software integration
- Technical troubleshooting
- Assistive technology design
- Engineering prototyping

## Project Background

Developed as an independent assistive technology project during my time at Saint Raphael Academy.

The project combines interests in computer science, accessibility, and practical engineering to explore how affordable technology can address real-world challenges.

## Author

**Davian Cabral**

Computer Science Honors Student  
University of Rhode Island  
Cook-Cohen Scholar

[LinkedIn](https://www.linkedin.com/in/davian-cabral/) |
[GitHub](https://github.com/davianc17)
