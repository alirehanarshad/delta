# Delta: Pure Python Voice Agent

**Delta** is a high-performance, privacy-first voice assistant that lets you control your PC using natural voice commands. By eliminating external AI APIs and LLMs, Delta offers **zero-latency** execution and functions **100% offline**.

Built entirely with standard Python libraries and system hooks, it acts as a lightweight bridge between your voice and your OS.

---

##  Why "Zero-AI"?

- **Privacy:** No voice data is ever uploaded to the cloud. Everything stays local.
- **Speed:** Instant command processing without waiting for API responses.
- **Reliability:** Works without an internet connection.
- **Efficiency:** Minimal CPU and RAM footprint compared to running heavy local models.

---

##  Feature Set

*   **System Commands:** Change volume, toggle mute, sleep, or restart your PC.
*   **App Launching:** Open any software (Browser, VS Code, Spotify) by name.
*   **Web Integration:** Quick-search Google, YouTube, or Wikipedia.
*   **Peripheral Control:** Simulate keyboard shortcuts ($Alt + Tab$, $Ctrl + C$, etc.) and mouse movements.
*   **Media Control:** Play/Pause, Next, and Previous track support for media players.

---

##  The Python Toolstack

Delta leverages the power of these local Python libraries:
*   **`SpeechRecognition`**: Captures and processes audio locally.
*   **`pyttsx3`**: Offline Text-to-Speech (TTS) engine.
*   **`PyAutoGUI`**: Controls mouse and keyboard inputs.
*   **`OS/Subprocess`**: Interacts directly with the Windows/Linux/macOS kernel.
*   **`Webbrowser`**: Standard library for web navigation.
