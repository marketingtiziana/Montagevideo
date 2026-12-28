import sys, subprocess, numpy as np, cv2
VID, OUT = sys.argv[1], sys.argv[2]; pts = [(float(a), b) for a, b in (l.split()[:3:2] for l in open(sys.argv[3]))]
W, H, N, PRE = 1920, 1080, 16, 0.40
DET = cv2.FaceDetectorYN.create('/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/models/yunet.onnx', '', (W, H), 0.7)
rows = []
for t, word in pts:
    t0 = t - PRE
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t0:.3f}', '-i', VID, '-frames:v', str(N), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fr = [np.frombuffer(raw[i * W * H * 3:(i + 1) * W * H * 3], np.uint8).reshape(H, W, 3) for i in range(len(raw) // (W * H * 3))]
    a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t0:.3f}', '-i', VID, '-t', f'{N / 25:.2f}', '-af', 'highpass=f=200', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    _, f = DET.detect(fr[0])
    if f is None: continue
    r = max(f, key=lambda r: r[2] * r[3]); mx, my = (r[10] + r[12]) / 2, (r[11] + r[13]) / 2; s = int(r[2] * 0.75)
    tiles = []
    for i, im in enumerate(fr):
        crop = im[max(0, int(my - s * 0.55)):int(my + s * 0.45), max(0, int(mx - s / 2)):int(mx + s / 2)]
        crop = cv2.resize(crop, (150, 150))
        seg = a[i * 640:(i + 1) * 640]; lv = 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-6) if len(seg) else -90
        bar = np.full((40, 150, 3), 255, np.uint8); hgt = int(np.clip((lv + 60) / 50, 0, 1) * 36)
        cv2.rectangle(bar, (20, 38 - hgt), (130, 38), (60, 60, 220), -1)
        cv2.putText(bar, f"{int((i * 0.04 - PRE) * 1000):+d}", (2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 0, 0), 1)
        tiles.append(np.vstack([crop, bar]))
    row = np.hstack(tiles)
    lab = np.full((24, row.shape[1], 3), 235, np.uint8); cv2.putText(lab, f"t={t:.2f}s  mot: {word}  (barres = niveau de la voix ; 0 = debut du mot)", (6, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 1)
    rows.append(np.vstack([lab, row]))
cv2.imwrite(OUT, np.vstack(rows))
