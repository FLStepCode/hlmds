import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras.applications import MobileNet
from tensorflow.keras.applications.mobilenet import preprocess_input, decode_predictions

cv2.namedWindow("preview")
vc = cv2.VideoCapture(0)

if vc.isOpened():
    rval, frame = vc.read()
else:
    rval = False

model = MobileNet(weights='imagenet')

while rval:
    cv2.imshow("preview", frame)
    rval, frame = vc.read()
    x = cv2.resize(frame, (224, 224))
    x = tf.keras.utils.img_to_array(x)
    x = np.expand_dims(x, axis=0)
    x = preprocess_input(x)
    preds = model.predict(x)
    decoded_preds = decode_predictions(preds, top=3)[0]
    for i, (imagenet_id, label, score) in enumerate(decoded_preds):
        print(f"{i + 1}. {label}: {score:.4f}")
    key = cv2.waitKey(20)
    if key == 27:
        break
cv2.destroyWindow("preview")
vc.release()
