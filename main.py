import cv2
from fer.fer import FER

def main():
    # Initialize the detector
    detector = FER(mtcnn=True) # Use MTCNN for better face detection if available, else standard

    # Initialize webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Detect emotions
        # FER returns a list of dictionaries e.g., [{'box': (x, y, w, h), 'emotions': {'angry': 0.0, ...}}]
        emotions = detector.detect_emotions(frame)

        # Draw bounding boxes and text
        for person in emotions:
            box = person["box"]
            emotion_dict = person["emotions"]
            
            # Find the dominant emotion
            top_emotion = max(emotion_dict, key=emotion_dict.get)
            score = emotion_dict[top_emotion]

            x, y, w, h = box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            text = f"{top_emotion}: {score:.2f}"
            cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (36, 255, 12), 2)

        # Display the resulting frame
        cv2.imshow('Emotion Detection', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
