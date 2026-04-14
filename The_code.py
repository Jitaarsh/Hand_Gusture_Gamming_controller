import mediapipe as mp
import cv2
import math 
import keyboard as k

current_controls={
    "mid":"f",
    "thumb":"a",
    "index":"w",
    "palm":"space",
    "pinky":"d"
}

# Helpe: calculate angle between 3 points
def calculate_angle(a, b, c):
    ab = math.sqrt((b.x - a.x)**2 + (b.y - a.y)**2 + (b.z - a.z)**2)
    # here we use Cos(θ) to detect the angle of the finger and chack wather it is bend or not
    #use euclidean norm
    bc = math.sqrt((b.x - c.x)**2 + (b.y - c.y)**2 + (b.z - c.z)**2)
    ac = math.sqrt((c.x - a.x)**2 + (c.y - a.y)**2 + (c.z - a.z)**2)
    if ab * bc == 0:
        return 0
    angle = math.acos((ab**2 + bc**2 - ac**2) / (2 * ab * bc))
    return math.degrees(angle)

activate_key=set()
def is_palm_up(landmark_dict):
    all_fingers_extended = all(
        landmark_dict[finger][3].y < landmark_dict[finger][1].y  # tip < pip
        for finger in ["thumb", "index", "mid", "ring", "pinky"]
    )
    
    index_mcp_z = landmark_dict["index"][0].z
    pinky_mcp_z = landmark_dict["pinky"][0].z
    flat_palm = abs(index_mcp_z - pinky_mcp_z) < 0.05  # smaller diff means palm is flat

    if all_fingers_extended and flat_palm:
        cv2.putText(frame, 'Palm_Detected', (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 150), 2)
        return is_palm_up

def is_thumb_up(landmark_dict):
    thumb_angle = calculate_angle(landmark_dict["thumb"][0], landmark_dict["thumb"][1], landmark_dict["thumb"][3])
    folded_fingers = 0

    for finger in ["index", "mid", "ring", "pinky"]:
        angle = calculate_angle(landmark_dict[finger][0], landmark_dict[finger][1], landmark_dict[finger][3])
        if angle < 120:  
            folded_fingers += 1

    if folded_fingers == 4 and thumb_angle > 150:
        cv2.putText(frame, 'thumbs_up !!!!', (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 150), 2)
        return is_thumb_up
    

def is_index_up(landmark_dict):
    index_tip_y=landmark_dict["index"][3].y
    other_tips=[
        landmark_dict["thumb"][3].y,
        landmark_dict["mid"][3].y,
        landmark_dict["ring"][3].y,
        landmark_dict["pinky"][3].y
    ]
    others_down=all(index_tip_y < y -0.02 for y in other_tips)

    mid_angle=calculate_angle(landmark_dict["mid"][0],landmark_dict["mid"][2],landmark_dict["mid"][3])
    ring_angle=calculate_angle(landmark_dict["ring"][0],landmark_dict["ring"][2],landmark_dict["ring"][3])
    pinky_angle=calculate_angle(landmark_dict["pinky"][0],landmark_dict["pinky"][2],landmark_dict["pinky"][3])

    if others_down and mid_angle < 140 and ring_angle < 140 and pinky_angle < 140:
        cv2.putText(frame, 'index_up !!!!', (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 150), 2)
        return is_index_up


def is_middle_finger_up(landmark_dict):
    mid_tip_y=landmark_dict["mid"][3].y
    other_tips=[
        landmark_dict["thumb"][3].y,
        landmark_dict["index"][3].y,
        landmark_dict["ring"][3].y,
        landmark_dict["pinky"][3].y
    ]
    others_down=all(mid_tip_y < y -0.02 for y in other_tips)

    mid_angle=calculate_angle(landmark_dict["index"][0],landmark_dict["index"][2],landmark_dict["index"][3])
    ring_angle=calculate_angle(landmark_dict["ring"][0],landmark_dict["ring"][2],landmark_dict["ring"][3])
    pinky_angle=calculate_angle(landmark_dict["pinky"][0],landmark_dict["pinky"][2],landmark_dict["pinky"][3])

    if others_down and mid_angle < 140 and ring_angle < 140 and pinky_angle < 140:
        cv2.putText(frame, 'middle_funger_up !!!!', (10,160), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 150), 2)
        return is_middle_finger_up


def is_pinky_up(landmark_dict):
    pinky_tip_y=landmark_dict["pinky"][3].y
    other_tips=[
        landmark_dict["thumb"][3].y,
        landmark_dict["index"][3].y,
        landmark_dict["ring"][3].y,
        landmark_dict["mid"][3].y
    ]
    others_down=all(pinky_tip_y < y -0.02 for y in other_tips)

    mid_angle=calculate_angle(landmark_dict["index"][0],landmark_dict["index"][2],landmark_dict["index"][3])
    ring_angle=calculate_angle(landmark_dict["ring"][0],landmark_dict["ring"][2],landmark_dict["ring"][3])
    pinky_angle=calculate_angle(landmark_dict["mid"][0],landmark_dict["mid"][2],landmark_dict["mid"][3])

    if others_down and mid_angle < 140 and ring_angle < 140 and pinky_angle < 140:
        cv2.putText(frame, 'pinky_up !!!!', (10, 190), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 150), 2)
        return is_palm_up

def controler(decteted, keyword):
    if decteted:
        if keyword not in activate_key:
            k.press(keyword)
            activate_key.add(keyword)
    else:
        if keyword in activate_key:
            k.release(keyword)
            activate_key.remove(keyword)

def Update_keys(a,b,c,d,e):
    current_controls["mid"] =a
    current_controls["thumb"]=b
    current_controls["index"]=c
    current_controls["palm"]=d
    current_controls["pinky"]=e


def check_controleryype(key,landmark_dict):
    
    controler(is_middle_finger_up(landmark_dict),current_controls["mid"])
    controler(is_thumb_up(landmark_dict),current_controls["thumb"])
    controler(is_index_up(landmark_dict),current_controls["index"])
    controler(is_palm_up(landmark_dict),current_controls["palm"])
    controler(is_pinky_up(landmark_dict),current_controls["pinky"])

    
def hand_landmark(landmark):
    try:
        wrist= landmark[0]
        thumb_end=landmark[1]
        thumb_mid=landmark[2]
        thumb_mid_mid=landmark[3]
        thumb_tip=landmark[4]

        index_end=landmark[5]
        index_mid=landmark[6]
        index_mid_mid=landmark[7]
        index_tip=landmark[8]
        
        mid_end=landmark[9]
        mid_mid=landmark[10]
        mid_mid_mid=landmark[11]
        mid_tip=landmark[12]
        
        ring_end=landmark[13]
        ring_mid=landmark[14]
        ring_mid_mid=landmark[15]
        ring_tip=landmark[16]
        
        pinky_end=landmark[17]
        pinky_mid=landmark[18]
        pinky_mid_mid=landmark[19]
        pinky_tip=landmark[20]

        landmark_dict={
            "wrist": wrist,
            "thumb": (thumb_end,thumb_mid,thumb_mid_mid,thumb_tip),
            "index": (index_end,index_mid,index_mid_mid,index_tip),
            "mid": (mid_end,mid_mid,mid_mid_mid,mid_tip),
            "ring":(ring_end,ring_mid,ring_mid_mid,ring_tip),
            "pinky":(pinky_end,pinky_mid,pinky_mid_mid,pinky_tip)
        }
        return landmark_dict
    except Exception as e:
        print(e)
    finally:
        key=None
        check_controleryype(key,landmark_dict)


    

'''
# Initialize webcam
cap = cv2.VideoCapture(0)
# Initialize hand tracking module
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.5,  # Increased accuracy
    min_tracking_confidence=0.5#i changed it to 5 from 0.8
)
mp_drawing = mp.solutions.drawing_utils    
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:  # Exit if webcam fails
        print("the camera can not be accsed")
        break
    
    # Convert frame to RGB for MediaPipe processing
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frame_rgb)
 # Draw hand landmarks if detected
    if result.multi_hand_landmarks:
        for hand_landmarks,handass in zip(result.multi_hand_landmarks, result.multi_handedness):
            
            hand_marks = hand_landmarks.landmark
            lable=handass.classification[0].label # chack if the hand is left or right
            scare=handass.classification[0].score # the confidence score
            mp.solutions.drawing_utils.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )
            h, w, _=frame.shape
            cx=int(hand_landmarks.landmark[0]. x * w)
            cy=int(hand_landmarks.landmark[0]. y * h) 
            cv2.putText(frame, f'{lable} Hand', (cx, cy - 20), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (255, 0, 0), 2)
            hand_landmark(hand_marks)
            
            
    # Display the frame
    cv2.imshow("Hand Tracking", frame)
# wrong code
    # Exite whn 'a' key is pressed
    if cv2.waitKey(2) & 0xFF == ord("q"):
        print("Exiting Hand Tracking...")
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
#gaming_controller_using_HandGestureRecog
'''

def run_hand_tracking():

    global frame  # because your gesture functions use frame


    cap = cv2.VideoCapture(0)

    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    mp_drawing = mp.solutions.drawing_utils

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("the camera can not be accessed")
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(frame_rgb)

        if result.multi_hand_landmarks:
            for hand_landmarks, handass in zip(
                result.multi_hand_landmarks,
                result.multi_handedness
            ):

                hand_marks = hand_landmarks.landmark
                label = handass.classification[0].label

                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                h, w, _ = frame.shape
                cx = int(hand_landmarks.landmark[0].x * w)
                cy = int(hand_landmarks.landmark[0].y * h)

                cv2.putText(frame, f'{label} Hand',
                            (cx, cy - 20),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (255, 0, 0), 2)

                landmark_dic=hand_landmark(hand_marks)

        cv2.imshow("Hand Tracking", frame)

        key=cv2.waitKey(2) &0xFF
        if key== ord('y'):
            check_controleryype(key,landmark_dic)
        elif key== ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
if __name__ == "__main__":
    run_hand_tracking()
