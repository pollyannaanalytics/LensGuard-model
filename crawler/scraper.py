from pathlib import Path

import cv2
from yt_dlp import YoutubeDL


def download_video(url, output_dir="data/videos"):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "quiet": True,
        "outtmpl": str(output_dir / "%(id)s.%(ext)s"),
        "format": "bestvideo[ext=mp4][height<=720]",
        "remote_components": ["ejs:github"],
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = info["id"]
        video_path = Path(ydl.prepare_filename(info))

    return video_path, video_id


def extract_frame(video_path, output_dir, fps=0.5, start_sec=None, end_sec=None):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")

    src_fps = cap.get(cv2.CAP_PROP_FPS)
    step = round(src_fps / fps)

    start_frame = int(start_sec * src_fps) if start_sec is not None else 0
    end_frame = int(end_sec * src_fps) if end_sec is not None else None

    if start_frame > 0:
        cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)

    frame_idx = start_frame
    saved = 0

    while True:
        ok = cap.grab()
        if not ok:
            break

        if end_frame is not None and frame_idx > end_frame:
            break

        if frame_idx % step == 0:
            ok, frame = cap.retrieve()
            if not ok:
                break

            saved += 1
            out_path = output_dir / f"frame_{saved:05d}.jpg"
            cv2.imwrite(str(out_path), frame)
        frame_idx += 1

    cap.release()
    return output_dir, saved


def scrape(url, fps=0.5, start_sec=None, end_sec=None, data_dir="data"):
    data_dir = Path(data_dir)

    print(f"Downloading {url} ...")
    video_path, video_id = download_video(url, output_dir=data_dir / "videos")
    print(f"Saved video: {video_path}")

    frames_dir = data_dir / "frames/negative" / video_id
    print(f"Extracting frames at {fps} fps -> {frames_dir}")
    _, saved = extract_frame(
        str(video_path),
        output_dir=frames_dir,
        fps=fps,
        start_sec=start_sec,
        end_sec=end_sec,
    )
    print(f"Extracted {saved} frames")

    return frames_dir, saved


if __name__ == "__main__":
    scrape(
        "each_youtube_url",
        fps=2,
        start_sec=20,
        end_sec=29,
    )
