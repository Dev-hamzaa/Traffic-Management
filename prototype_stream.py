from __future__ import annotations

import importlib.util
import os
import threading
import time
from pathlib import Path


class PrototypeTrafficStream:
    def __init__(self) -> None:
        base_dir = Path(__file__).resolve().parent
        self.model_path = base_dir / "models" / "yolov8n.pt"
        self.default_video_path = base_dir / "static" / "traffic-video.mp4"
        self.upload_dir = base_dir / "static" / "uploads"
        self.upload_video_path = self.upload_dir / "current-video.mp4"
        self.allowed_classes = {"bicycle", "car", "motorcycle", "bus", "truck"}
        self._load_lock = threading.Lock()
        self._model = None
        self._cv2 = None

    def ensure_upload_dir(self) -> None:
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    def get_active_video_path(self) -> Path:
        if self.upload_video_path.exists():
            return self.upload_video_path
        return self.default_video_path

    def get_active_video_label(self) -> str:
        active_path = self.get_active_video_path()
        try:
            relative_path = active_path.relative_to(Path(__file__).resolve().parent)
        except ValueError:
            relative_path = active_path
        return str(relative_path).replace(os.sep, "/")

    def get_status(self) -> tuple[bool, str]:
        missing_packages = [
            package
            for package in ("cv2", "ultralytics", "torch")
            if importlib.util.find_spec(package) is None
        ]
        if missing_packages:
            package_list = ", ".join(missing_packages)
            return False, f"Missing runtime packages: {package_list}"
        if not self.model_path.exists():
            return False, f"Missing model file: {self.model_path.name}"
        active_video_path = self.get_active_video_path()
        if not active_video_path.exists():
            return False, f"Missing video file: {active_video_path.name}"
        return True, "Prototype stream is ready."

    def _load_model(self):
        with self._load_lock:
            if self._model is not None and self._cv2 is not None:
                return self._cv2, self._model

            import cv2  # type: ignore
            from ultralytics import YOLO  # type: ignore

            self._cv2 = cv2
            self._model = YOLO(str(self.model_path))
            return self._cv2, self._model

    @staticmethod
    def _class_name(model, class_id: int) -> str:
        names = getattr(model, "names", {})
        if isinstance(names, dict):
            return str(names.get(class_id, f"class_{class_id}"))
        if isinstance(names, list) and 0 <= class_id < len(names):
            return str(names[class_id])
        return f"class_{class_id}"

    def generate_mjpeg_stream(self):
        ready, message = self.get_status()
        if not ready:
            raise RuntimeError(message)

        cv2, model = self._load_model()
        active_video_path = self.get_active_video_path()
        capture = cv2.VideoCapture(str(active_video_path))
        if not capture.isOpened():
            raise RuntimeError(f"Unable to open video: {active_video_path.name}")

        try:
            while True:
                ok, frame = capture.read()
                if not ok:
                    capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue

                results = model.predict(frame, imgsz=640, conf=0.35, verbose=False)
                boxes = results[0].boxes

                for box in boxes:
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    class_name = self._class_name(model, class_id)
                    if class_name not in self.allowed_classes:
                        continue
                    label = f"{class_name} {confidence:.2f}"

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 220, 255), 2)
                    cv2.putText(
                        frame,
                        label,
                        (x1, max(25, y1 - 8)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.65,
                        (0, 220, 255),
                        2,
                    )

                cv2.putText(
                    frame,
                    "Prototype Live Detection",
                    (18, 32),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (255, 255, 255),
                    2,
                )

                success, buffer = cv2.imencode(".jpg", frame)
                if not success:
                    continue

                yield (
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n\r\n" + buffer.tobytes() + b"\r\n"
                )
                time.sleep(0.03)
        finally:
            capture.release()


prototype_stream = PrototypeTrafficStream()
