import cv2

#stream_url = "rtsp://ipgguest:Ipgguest123!$@10.152.9.147/axis-media/media.amp?"
stream_url = "rtsp://ipgguest:Ipgguest123!$@10.152.9.147/axis-media/media.amp?camera=2"#cam 1 visual cam 2 thermal

def main():
    cap = cv2.VideoCapture(stream_url)

    if not cap.isOpened():
        print("❌ Failed to open camera stream")
        return

    print("✅ Connected to camera. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("⚠️ Failed to grab frame")
            break

        # Show the frame
        cv2.imshow("IP Camera Stream", frame)

        # Press 'q' to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()



