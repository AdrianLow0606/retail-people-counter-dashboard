import cv2
import pandas as pd
from datetime import datetime
import os

video_path = "data/sample_video2.mp4"
output_path = "outputs/processed_video2.mp4"
csv_path = "data/people_log2.csv"
os.makedirs("outputs", exist_ok=True)
os.makedirs("data", exist_ok=True)

cap = cv2.VideoCapture(video_path)
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)
#this sets fps to 20 if fps cannot be detected successfully
if fps == 0:
    fps = 20

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

line_y = height // 2
count = 0
frame_numbering = 0
last_count_frame = 0
cooldown_frames = 30
logs = []
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_numbering += 1
    mask = fgbg.apply(frame)
    _, mask = cv2.threshold(mask, 200, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.line(frame, (0, line_y), (width, line_y),(255,0,0),2)
    
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 1000:
            continue

        x, y, w, h = cv2.boundingRect(contour)
        center_x = x + w // 2
        center_y = y + h // 2
        #if w > 50 and h > 50:  # Filter out small contours
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.circle(frame, (center_x, center_y), 4, (0,0,255), -1)

        if center_y > line_y and frame_numbering - last_count_frame > cooldown_frames:
            count += 1
            last_count_frame = frame_numbering 
            logs.append({
                "timestamp": datetime.now(),
                "event": "entry",
                "count": count
            })
        
    cv2.putText(
        frame,
        f"Total Count/Footfall: {count}",
        (30,50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2
    )

    out.write(frame)

    cv2.imshow("Retail People Counter", frame)
    

    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

df = pd.DataFrame(logs)
df.to_csv(csv_path, index=False)

print(f"Processing complete.\nTotal footfall/people counted: {count}\nLog saved to: {csv_path}\nProcessed video saved to: {output_path}")
