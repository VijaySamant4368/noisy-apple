import cv2 as cv
import numpy as np
import ffmpeg

SOURCE_VIDEO = "tiny-bad-apple.mp4"
OUTPUT_FILE_NAME = "tiny-noisy-apple.mp4"
WHITE_LOWER_THRESHOLD = 200

WHITE_MOVT_SPEED = 2
WHITE_MOVT_AXIS = 1
BLACK_MOVT_SPEED = 5
BLACK_MOVT_AXIS = 0

#TODO: Check different Codecs
VIDEO_CODEC = "mp4v"
# FPS = 30

capture = cv.VideoCapture(SOURCE_VIDEO)

#TODO: Manage custom FPS
# FPS = min(int(capture.get(cv.CAP_PROP_FPS)), FPS)
FPS = int(capture.get(cv.CAP_PROP_FPS))

n_frames = int(capture.get(cv.CAP_PROP_FRAME_COUNT))


H = int(capture.get(cv.CAP_PROP_FRAME_HEIGHT))
W = int(capture.get(cv.CAP_PROP_FRAME_WIDTH))

first_frame = np.random.randint(0, 2, size=(H, W)).astype(bool)
frame_idx = 0
output_frames = []
isTrue = True

out = cv.VideoWriter(
                OUTPUT_FILE_NAME, 
                cv.VideoWriter_fourcc(*VIDEO_CODEC),
                FPS,
                (W, H)
            )

while True:
    isTrue, frame = capture.read()
    if not isTrue: break
    gray_frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    bool_frame:np.ndarray = gray_frame>WHITE_LOWER_THRESHOLD
    
    white_shift = np.roll(first_frame, frame_idx*WHITE_MOVT_SPEED, WHITE_MOVT_AXIS)
    black_shift = np.roll(first_frame, frame_idx*BLACK_MOVT_SPEED, BLACK_MOVT_AXIS)

    out.write(
        cv.cvtColor(
            np.where(bool_frame, white_shift, black_shift).astype(np.uint8)*255, 
            cv.COLOR_GRAY2BGR)
        )
    frame_idx += 1
capture.release()
out.release()
print("Successfully added video without audio")

print("Now adding audio")

#AUdio stuffz here

video_input = ffmpeg.input(OUTPUT_FILE_NAME)
audio_input = ffmpeg.input(SOURCE_VIDEO)

(
    ffmpeg
    .output(video_input, audio_input, OUTPUT_FILE_NAME + '_with_audio.mp4',
            vcodec='copy', acodec='aac', shortest=None)
    .run()
)