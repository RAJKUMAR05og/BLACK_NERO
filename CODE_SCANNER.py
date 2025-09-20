import cv2
import numpy as np
import random


def order_points(pts):
    rect = np.zeros((4, 2), dtype="float32")
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]

    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    return rect


def four_point_transform(image, pts):
    rect = order_points(pts)
    (tl, tr, br, bl) = rect
    widthA = np.linalg.norm(br - bl)
    widthB = np.linalg.norm(tr - tl)
    maxWidth = max(int(widthA), int(widthB), 1000)     # Minimum width 1000
    heightA = np.linalg.norm(tr - br)
    heightB = np.linalg.norm(tl - bl)
    maxHeight = max(int(heightA), int(heightB), 1400)  # Minimum height 1400
    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]], dtype="float32")
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))
    print("Warped image shape:", warped.shape)
    return warped


# Load image
image = cv2.imread('IMAGE/img1.jpeg')
if image is None:
    print("Error: Image not found or Path is incorrect.")
    exit()


# Preprocessing
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edged = cv2.Canny(blurred, 75, 200)


# Find contour of OMR sheet
cnts, _ = cv2.findContours(edged.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
docCnt = None
if len(cnts) > 0:
    cnts = sorted(cnts, key=cv2.contourArea, reverse=True)
    for c in cnts:
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        if len(approx) == 4:
            docCnt = approx
            break

if docCnt is not None:
    display = image.copy()
    cv2.drawContours(display, [docCnt], -1, (0, 255, 0), 3)
    cv2.imshow("Detected Contour", display)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

warped = four_point_transform(gray, docCnt.reshape(4, 2))

cv2.imshow("Warped Gray", warped)
cv2.waitKey(0)
cv2.destroyAllWindows()


# Perspective transform
paper = four_point_transform(image, docCnt.reshape(4, 2))
warped = four_point_transform(gray, docCnt.reshape(4, 2))

# Use adaptive threshold instead of Otsu's method for better separation
thresh = cv2.adaptiveThreshold(warped, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                               cv2.THRESH_BINARY_INV, 25, 10)

# Show the threshold image for debugging
cv2.imshow("Threshold Image", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Find contours for all shapes
cnts, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL,
                           cv2.CHAIN_APPROX_SIMPLE)
print(f"Total contours found: {len(cnts)}")  # Debug print total contours

# Filter contours for bubbles with relaxed size/aspect ratio filter
questionCnts = []
for c in cnts:
    (x, y, w, h) = cv2.boundingRect(c)
    aspectRatio = w / float(h)
    if 10 <= w <= 90 and 10 <= h <= 90 and 0.5 <= aspectRatio <= 1.5:
        questionCnts.append(c)

print(f"Contours after filtering for bubbles: {len(questionCnts)}")  # Debug print filtered bubbles

# Sort contours top to bottom
questionCnts = sorted(questionCnts, key=lambda c: cv2.boundingRect(c)[1])

# Show detected bubbles for visual confirmation
for c in questionCnts:
    x, y, w, h = cv2.boundingRect(c)
    cv2.rectangle(paper, (x, y), (x + w, y + h), (255, 0, 0), 2)
cv2.imshow("Bubble Detection Preview", paper)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Organize bubbles into groups of 4 (A-D options) for each question
questions = []
for i in range(0, len(questionCnts), 4):
    cntsRow = sorted(questionCnts[i:i + 4], key=lambda c: cv2.boundingRect(c)[0])
    questions.append(cntsRow)

# Your answers for first 20 questions, random for the rest
answer_key = {
    1: 'a', 2: 'c', 3: 'c', 4: 'c', 5: 'c', 6: 'a',
    7: 'c', 8: 'c', 9: 'b', 10: 'c', 11: 'a', 12: 'a',
    13: 'd', 14: 'a', 15: 'b', 16: ['a', 'b', 'c', 'd'], 17: 'c', 18: 'd', 19: 'a', 20: 'b'
}
for q in range(21, 101):
    answer_key[q] = random.choice(['a', 'b', 'c', 'd'])

idx_to_choice = {0: 'a', 1: 'b', 2: 'c', 3: 'd'}

# Score each question
correct = 0
for (q, cnts) in enumerate(questions, start=1):
    bubbled = None
    for (i, c) in enumerate(cnts):
        mask = np.zeros(thresh.shape, dtype="uint8")
        cv2.drawContours(mask, [c], -1, 255, -1)
        total = cv2.countNonZero(cv2.bitwise_and(thresh, thresh, mask=mask))

        if bubbled is None or total > bubbled[0]:
            bubbled = (total, i)

    user_answer = idx_to_choice[bubbled[1]]
    correct_answer = answer_key[q]

    if isinstance(correct_answer, list):
        is_correct = user_answer in correct_answer
    else:
        is_correct = user_answer == correct_answer

    color = (0, 255, 0) if is_correct else (0, 0, 255)
    if is_correct:
        correct += 1

    c = cnts[bubbled[1]]
    x, y, w, h = cv2.boundingRect(c)
    cv2.rectangle(paper, (x, y), (x + w, y + h), color, 3)

print(f'Score: {correct}/{len(questions)}')

cv2.imwrite('IMAGE/graded_omr.png', paper)
print("Graded OMR saved as IMAGE/graded_omr.png")

cv2.imshow('Graded OMR', paper)
cv2.waitKey(0)
cv2.destroyAllWindows()