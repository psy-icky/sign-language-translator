import cv2
import mediapipe as mp
from gesture_recognizer import recognize_gesture

def main():
    # Initialize MediaPipe Hands setup
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    
    # Configure the Hand tracking model
    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )
    
    # Initialize the camera (0 is usually the default webcam)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open the camera.")
        return

    print("Starting sign language tracking... Press 'q' to quit.")

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue

        # Flip the frame horizontally for a later selfie-view display
        # Convert the BGR image to RGB
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # To improve performance, optionally mark the image as not writeable to
        # pass by reference.
        rgb_frame.flags.writeable = False
        results = hands.process(rgb_frame)
        
        # Draw the hand annotations on the frame.
        rgb_frame.flags.writeable = True
        frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2BGR)
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )
                
                # Recognize gesture
                gesture = recognize_gesture(hand_landmarks)
                
                # Display the gesture text on the screen
                cv2.putText(frame, f"Sign: {gesture}", (20, 50), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

        # Show the processed image
        cv2.imshow('Sign Language Tracking', frame)
        
        # Stop if 'q' is pressed
        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

    # Clean up and close windows
    hands.close()
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
