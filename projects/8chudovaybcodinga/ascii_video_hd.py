import argparse
import os
import shutil
import subprocess
import sys
import time
import cv2
import numpy as np

ASCII_CHARS = np.array(
    list(
        " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
    )
)


def play_ascii_video(video_path, use_color=True, clip_limit=2.0, mute=False):
  if not os.path.exists(video_path):
    print(f"Ошибка: файл '{video_path}' не найден.", file=sys.stderr)
    sys.exit(1)

  cap = cv2.VideoCapture(video_path)
  if not cap.isOpened():
    print(f"Ошибка: не удалось открыть видео '{video_path}'.", file=sys.stderr)
    sys.exit(1)

  fps = cap.get(cv2.CAP_PROP_FPS)
  if fps <= 0:
    fps = 30.0
  frame_duration = 1.0 / fps

  clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))

  audio_process = None
  if not mute and shutil.which("ffplay"):
    audio_process = subprocess.Popen(
        [
            "ffplay",
            "-nodisp",
            "-autoexit",
            "-loglevel",
            "quiet",
            video_path,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
  elif not mute:
    print(
        "Предупреждение: ffplay не найден, запуск без звука (установите: brew install ffmpeg)",
        file=sys.stderr,
    )
    time.sleep(1.5)

  sys.stdout.write("\033[?25l\033[2J")
  sys.stdout.flush()

  start_time = time.perf_counter()
  frame_idx = 0

  try:
    while True:
      target_time = start_time + frame_idx * frame_duration
      now = time.perf_counter()

      if now > target_time + frame_duration:
        ret = cap.grab()
        if not ret:
          break
        frame_idx += 1
        continue

      ret, frame = cap.read()
      if not ret:
        break

      term_cols, term_rows = shutil.get_terminal_size((80, 24))
      h, w, _ = frame.shape

      aspect_ratio = h / w
      new_w = term_cols
      new_h = int(new_w * aspect_ratio * 0.5)

      if new_h >= term_rows:
        new_h = term_rows - 1
        new_w = int(new_h / (aspect_ratio * 0.5))

      if new_w <= 0 or new_h <= 0:
        continue

      resized_bgr = cv2.resize(
          frame, (new_w, new_h), interpolation=cv2.INTER_AREA
      )
      gray = cv2.cvtColor(resized_bgr, cv2.COLOR_BGR2GRAY)
      enhanced_gray = clahe.apply(gray)

      indices = (
          enhanced_gray.astype(np.float32) / 255 * (len(ASCII_CHARS) - 1)
      ).astype(int)
      chars = ASCII_CHARS[indices]

      if use_color:
        rgb = cv2.cvtColor(resized_bgr, cv2.COLOR_BGR2RGB)
        lines = []
        for row_chars, row_rgb in zip(chars, rgb):
          line_parts = []
          last_color = None
          for ch, (r, g, b) in zip(row_chars, row_rgb):
            color = (r & 0xFC, g & 0xFC, b & 0xFC)
            if color != last_color:
              line_parts.append(f"\033[38;2;{color[0]};{color[1]};{color[2]}m")
              last_color = color
            line_parts.append(ch)
          lines.append("".join(line_parts))
        ascii_frame = "\n".join(lines) + "\033[0m"
      else:
        ascii_frame = "\n".join("".join(row) for row in chars)

      sys.stdout.write("\033[H" + ascii_frame)
      sys.stdout.flush()

      sleep_time = target_time - time.perf_counter()
      if sleep_time > 0:
        time.sleep(sleep_time)

      frame_idx += 1

  except KeyboardInterrupt:
    pass
  finally:
    sys.stdout.write("\033[0m\033[?25h\n")
    sys.stdout.flush()
    cap.release()
    if audio_process:
      audio_process.terminate()


def main():
  parser = argparse.ArgumentParser(
      description="Воспроизведение видео в виде ASCII-арта в терминале со звуком."
  )
  parser.add_argument("video", help="Путь к видеофайлу (например, my_video.mp4)")
  parser.add_argument(
      "--no-color",
      action="store_true",
      help="Запустить в черно-белом режиме",
  )
  parser.add_argument(
      "--contrast",
      type=float,
      default=2.0,
      help="Сила автоконтраста CLAHE (по умолчанию 2.0)",
  )
  parser.add_argument(
      "--mute",
      action="store_true",
      help="Воспроизвести без звука",
  )

  args = parser.parse_args()
  play_ascii_video(
      video_path=args.video,
      use_color=not args.no_color,
      clip_limit=args.contrast,
      mute=args.mute,
  )


if __name__ == "__main__":
  main()
