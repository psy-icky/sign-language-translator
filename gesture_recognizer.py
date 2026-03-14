def recognize_gesture(hand_landmarks):
    """
    Analyzes the 21 3D landmarks of a hand to determine a basic gesture sign.
    """
    # hand_landmarks.landmark[i] contains x, y, and z coordinates.
    # The y-axis in OpenCV corresponds to vertical height from the top of the image downwards.
    # Therefore, a lower y value means higher up on the screen.

    # Extract relevant landmark points
    thumb_tip = hand_landmarks.landmark[4]
    thumb_ip = hand_landmarks.landmark[3]
    index_tip = hand_landmarks.landmark[8]
    index_pip = hand_landmarks.landmark[6] # PIP joint (middle joint)
    middle_tip = hand_landmarks.landmark[12]
    middle_pip = hand_landmarks.landmark[10]
    ring_tip = hand_landmarks.landmark[16]
    ring_pip = hand_landmarks.landmark[14]
    pinky_tip = hand_landmarks.landmark[20]
    pinky_pip = hand_landmarks.landmark[18]

    # Array to track which fingers are extended (upwards)
    # [Thumb, Index, Middle, Ring, Pinky]
    fingers_extended = [False, False, False, False, False]
    
    # Thumb extension: check if tip is further out (using x-coordinate relative to IP joint)
    # Note: This is a simplification; a robust model would consider hand orientation and handedness.
    # For basic testing, we check if thumb tip is above its IP joint
    if thumb_tip.y < thumb_ip.y:
        fingers_extended[0] = True
        
    if index_tip.y < index_pip.y:
        fingers_extended[1] = True
        
    if middle_tip.y < middle_pip.y:
        fingers_extended[2] = True
        
    if ring_tip.y < ring_pip.y:
        fingers_extended[3] = True
        
    if pinky_tip.y < pinky_pip.y:
        fingers_extended[4] = True

    # --- Gesture Rules ---
    
    # All non-thumb fingers up: "Hello" or "Open Hand"
    if all(fingers_extended[1:5]):
        return "Hello / Open Hand"
    
    # Index and Middle up, others down: "Peace" or "V" sign
    if fingers_extended[1] and fingers_extended[2] and not fingers_extended[3] and not fingers_extended[4]:
        return "Peace Sign (V)"
        
    # All non-thumb fingers down: "Fist" or letter "A"/"S" approx.
    if not any(fingers_extended[1:5]):
        return "Fist / Closed"
        
    # Index up, others down: Pointing or letter "D" / "1"
    if fingers_extended[1] and not fingers_extended[2] and not fingers_extended[3] and not fingers_extended[4]:
        return "Pointing (1)"
        
    # Index and Pinky up (others down): "Rock on" or similar to "I Love You" if thumb is out
    if fingers_extended[1] and not fingers_extended[2] and not fingers_extended[3] and fingers_extended[4]:
        if fingers_extended[0]:
            return "I Love You"
        else:
            return "Rock On"
        
    # Default fallback
    return "Tracking..."
