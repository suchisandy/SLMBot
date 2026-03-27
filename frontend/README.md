# Frontend (Web Voice Button)

This is a zero-build static frontend that uses the browser Web Speech API:

- STT: `SpeechRecognition` / `webkitSpeechRecognition`
- TTS: `speechSynthesis`

Run with any static server (example):

```bash
python -m http.server 5173
```

Then open:

- http://localhost:5173/frontend/

Backend must be running at `http://localhost:8000`.
