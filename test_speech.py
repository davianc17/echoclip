import json
import vosk
import pyaudio

# Path to the downloaded Vosk speech recognition model
MODEL_PATH = "vosk-model-small-en-us-0.15"

SAMPLE_RATE = 16000
BUFFER_SIZE = 4000

# Initialize the offline speech recognition model
model = vosk.Model(MODEL_PATH)
recognizer = vosk.KaldiRecognizer(model, SAMPLE_RATE)

# Initialize microphone input
audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=SAMPLE_RATE,
    input=True,
    frames_per_buffer=BUFFER_SIZE
)

print("EchoClip Speech Recognition Prototype")
print("Listening... Press Ctrl+C to stop.")

try:
    while True:
        data = stream.read(
            BUFFER_SIZE,
            exception_on_overflow=False
        )

        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")

            if text:
                print(f"You said: {text}")

except KeyboardInterrupt:
    print("\nSpeech recognition stopped.")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()
