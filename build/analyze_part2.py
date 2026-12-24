# -*- coding: utf-8 -*-
"""2부 그림 상세 화면용 측정: 관절점(2부 YOLO11l-pose 960, 1부 YOLOv8x-pose-p6 768 — 큰 인물이 많아 작게 줄여 넣는 편이 정확했다), 구도, 비율, 피부색, 대표색. → build/analysis_part2.json
python3 build/analyze_part2.py <모델 파일> <PNG 폴더 또는 assets/img> [1]"""
import glob, json, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_requests2 import PR, ROOT
from make_requests import PROMPTS as P1
from ultralytics import YOLO
M = YOLO(sys.argv[1]); SRC = sys.argv[2]
F = {os.path.basename(f).rsplit(".", 1)[0]: f for e in ("png", "webp") for f in glob.glob(os.path.join(SRC, "**", "*." + e), recursive=True)}
def skin(a):
    y = cv2.cvtColor(a, cv2.COLOR_BGR2YCrCb); h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    return (y[..., 1] > 136) & (y[..., 1] < 176) & (y[..., 2] > 86) & (y[..., 2] < 128) & (h[..., 2] > 110) & (h[..., 1] > 25) & (h[..., 1] < 150)
LIMB = [(5, 7), (7, 9), (6, 8), (8, 10), (5, 6), (5, 11), (6, 12), (11, 12), (11, 13), (13, 15), (12, 14), (14, 16)]
def main():
    one = len(sys.argv) > 3 and sys.argv[3] == "1"  # 끝에 1을 붙이면 1부 그림
    out = {}
    for k in [k for k in P1 if not k.startswith("ref_") and "cover" not in k and k in F] if one else [k for k in PR if k.startswith("q")]:
        a = cv2.imread(F[k]); H, W = a.shape[:2]; r = M(a, verbose=False, conf=.3 if one else .18, imgsz=768 if one else 960)[0]; P = []
        for b, kp in zip(r.boxes, r.keypoints.data.cpu().numpy()): P.append(dict(c=round(float(b.conf), 2), box=[round(float(v / s), 4) for v, s in zip(b.xyxy[0], (W, H, W, H))], kp=[[round(float(x / W), 4), round(float(y / H), 4), round(float(c), 2)] for x, y, c in kp]))
        P.sort(key=lambda p: -(p["box"][2] - p["box"][0]) * (p["box"][3] - p["box"][1]))
        s = cv2.resize(a, (int(W * 480 / max(H, W)), int(H * 480 / max(H, W))), interpolation=cv2.INTER_AREA); h, w = s.shape[:2]
        sk = skin(s); mask = np.zeros((h, w), np.uint8)
        for p in P:
            q = [(int(x * w), int(y * h)) if c > .4 else None for x, y, c in p["kp"]]; sw = abs(q[5][0] - q[6][0]) if q[5] and q[6] else 30; t = max(6, int(sw * .38))
            for i, j in LIMB:
                if q[i] and q[j]: cv2.line(mask, q[i], q[j], 255, t)
            if q[5] and q[6] and q[11] and q[12]: cv2.fillPoly(mask, [np.array([q[5], q[6], q[12], q[11]])], 255)
            if q[0]: cv2.circle(mask, q[0], max(8, int(sw * .5)), 255, -1)
        rgb = cv2.cvtColor(s, cv2.COLOR_BGR2RGB).reshape(-1, 3).astype(np.float32); cv2.setRNGSeed(7)
        _, lb, ce = cv2.kmeans(rgb, 5, None, (3, 30, 1.), 2, cv2.KMEANS_PP_CENTERS); n = np.bincount(lb.ravel(), minlength=5); o = np.argsort(-n)
        hs = cv2.cvtColor(s, cv2.COLOR_BGR2HSV); L = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(float) / 2.55
        hist = cv2.calcHist([hs], [0, 1], None, [18, 8], [0, 180, 0, 256]); hist /= hist.sum()
        bd = int(min(h, w) * .08); fr = np.concatenate([s[:bd].reshape(-1, 3), s[:, :bd].reshape(-1, 3), s[:, -bd:].reshape(-1, 3)]); bh = cv2.calcHist([fr.reshape(1, -1, 3)], [0, 1, 2], None, [6, 6, 6], [0, 256] * 3); bh /= bh.sum()
        out[k] = dict(W=W, H=H, P=P, skin=round(float(sk.mean() * 100), 1), skinB=round(float((sk & (mask > 0)).mean() * 100), 1), pal=[["#%02x%02x%02x" % tuple(int(round(v)) for v in ce[i]), round(float(n[i] / n.sum() * 100), 1)] for i in o],
            sat=round(float(hs[..., 1].mean() / 2.55), 1), val=round(float(L.mean()), 1), con=round(float(L.std()), 1), warm=round(float(rgb[:, 0].mean() - rgb[:, 2].mean()), 1), hist=[round(float(v), 4) for v in hist.ravel()], bh=[round(float(v), 4) for v in bh.ravel()])
    json.dump(out, open(os.path.join(ROOT, "build", "analysis_part%d.json" % (1 if one else 2)), "w"), ensure_ascii=False); print(len(out), "장")
if __name__ == "__main__": main()
