# Emotion Detection

A simple real-time emotion detection application using OpenCV and the `fer` library.

## Setup

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: You might see some dependency conflicts if you have other heavy libraries installed. The application should still work if `fer` installs successfully.*

## Usage

1.  **Run the script:**
    ```bash
    python main.py
    ```

2.  **Controls:**
    *   The application will open a window showing your webcam feed.
    *   It will detect faces and display the dominant emotion (e.g., Happy, Angry, Neutral).
    *   Press **'q'** to quit the application.

## Troubleshooting

-   **Webcam not opening:** Ensure no other application is using the webcam.
-   **Slow performance:** The `fer` library with MTCNN can be resource-intensive. If it's too slow, check if your machine supports hardware acceleration or switch to a lighter model if available.