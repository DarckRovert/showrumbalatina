import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "assets-raw"
OUT_IMG_DIR = ROOT / "public" / "images"
OUT_VID_DIR = ROOT / "public" / "videos"

OUT_IMG_DIR.mkdir(parents=True, exist_ok=True)
OUT_VID_DIR.mkdir(parents=True, exist_ok=True)

# 6 unique recent videos (6.22.34 PM.mp4 is a cropped duplicate of 7.56.17 PM.mp4, kept in assets-raw/)
VIDEOS = [
    ("WhatsApp Video 2026-12-28 at 10.31.53 PM.mp4", "live-forasterito-huayno", "00:00:09"),
    ("WhatsApp Video 2026-12-28 at 10.32.19 PM.mp4", "live-salsa-esta-distancia", "00:00:12"),
    ("WhatsApp Video 2026-12-28 at 7.56.17 PM.mp4", "live-nido-de-amor", "00:00:35"),
    ("WhatsApp Video 2026-12-28 at 7.56.43 PM.mp4", "live-panuelito-cumbia", "00:00:22"),
    ("WhatsApp Video 2026-12-28 at 7.54.57 PM.mp4", "live-huayno-esos-tus-ojos", "00:00:20"),
    ("WhatsApp Video 2026-12-28 at 6.24.18 PM.mp4", "live-gala-salon-luces", "00:00:06"),
    ("WhatsApp Video 2026-12-28 at 6.24.17 PM.mp4", "live-balada-jesus-rojas", "00:00:06"),
    ("WhatsApp Video 2026-12-28 at 6.22.16 PM.mp4", "live-chupaca-cumbia", "00:00:05"),
]

# 4 real editorial photographs (from raw JPEGs and clean video frames)
PHOTOS = [
    ("WhatsApp Image 2026-12-28 at 6.24.18 P.jpeg", "banda-escenario", None, 1200, 900),
    ("WhatsApp Image 2026-12-28 at 6.24.18 PM.jpeg", "director-elenco", None, 960, 720),
    ("WhatsApp Video 2026-12-28 at 6.24.18 PM.mp4", "show-salon-luces", "00:00:23", 848, 480),
    ("WhatsApp Video 2026-12-28 at 7.56.17 PM.mp4", "show-pista-llena", "00:00:04", 848, 480),
]

GRADE_FILTER = "eq=contrast=1.05:saturation=1.06:brightness=0.01,vignette=PI/6"


def run_ffmpeg(args: list[str], label: str) -> None:
    cmd = ["ffmpeg", "-hide_banner", "-y", "-loglevel", "error", *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[FAIL] {label}: {res.stderr.strip()}", file=sys.stderr)
        raise SystemExit(res.returncode or 1)


def export_image_trio(src: Path, out_stem: Path, timestamp: str | None, width: int, height: int) -> None:
    base_input: list[str] = []
    if timestamp:
        base_input += ["-ss", timestamp]
    base_input += ["-i", str(src)]

    vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},{GRADE_FILTER}"

    # AVIF (libaom-av1 still image)
    run_ffmpeg(
        [
            *base_input,
            "-frames:v", "1",
            "-vf", vf,
            "-c:v", "libaom-av1",
            "-still-picture", "1",
            "-cpu-used", "6",
            "-crf", "30",
            "-b:v", "0",
            "-pix_fmt", "yuv420p",
            str(out_stem.with_suffix(".avif")),
        ],
        f"{out_stem.name}.avif",
    )

    # WebP
    run_ffmpeg(
        [
            *base_input,
            "-frames:v", "1",
            "-vf", vf,
            "-c:v", "libwebp",
            "-quality", "82",
            "-compression_level", "6",
            str(out_stem.with_suffix(".webp")),
        ],
        f"{out_stem.name}.webp",
    )

    # JPG
    run_ffmpeg(
        [
            *base_input,
            "-frames:v", "1",
            "-vf", vf,
            "-c:v", "mjpeg",
            "-q:v", "3",
            str(out_stem.with_suffix(".jpg")),
        ],
        f"{out_stem.name}.jpg",
    )


def main() -> int:
    if not RAW_DIR.is_dir():
        print(f"[FAIL] No existe {RAW_DIR}", file=sys.stderr)
        return 1

    total_video_bytes = 0
    for src_name, slug, poster_ts in VIDEOS:
        src = RAW_DIR / src_name
        if not src.is_file():
            print(f"[FAIL] Falta origen: {src}", file=sys.stderr)
            return 1

        out_mp4 = OUT_VID_DIR / f"{slug}.mp4"
        print(f"[PROC] Video {slug}.mp4 ...", flush=True)
        run_ffmpeg(
            [
                "-i", str(src),
                "-map", "0:v:0",
                "-map", "0:a:0?",
                "-c:v", "libx264",
                "-preset", "medium",
                "-profile:v", "high",
                "-level", "4.0",
                "-pix_fmt", "yuv420p",
                "-crf", "26",
                "-maxrate", "850k",
                "-bufsize", "1700k",
                "-c:a", "aac",
                "-b:a", "112k",
                "-ac", "2",
                "-ar", "44100",
                "-movflags", "+faststart",
                str(out_mp4),
            ],
            f"encode {slug}.mp4",
        )

        # Validate 1s decode
        run_ffmpeg(
            ["-v", "error", "-i", str(out_mp4), "-t", "1", "-f", "null", "-"],
            f"verify decode {slug}.mp4",
        )

        size_bytes = out_mp4.stat().st_size
        total_video_bytes += size_bytes
        print(f"[OK]   {slug}.mp4 ({size_bytes / (1024 * 1024):.2f} MB)", flush=True)

        # Export matching poster (848x480)
        poster_stem = OUT_IMG_DIR / f"video-{slug}"
        export_image_trio(src, poster_stem, poster_ts, 848, 480)
        print(
            f"[OK]   video-{slug}.{{avif,webp,jpg}} "
            f"({poster_stem.with_suffix('.avif').stat().st_size // 1024}KB / "
            f"{poster_stem.with_suffix('.webp').stat().st_size // 1024}KB / "
            f"{poster_stem.with_suffix('.jpg').stat().st_size // 1024}KB)",
            flush=True,
        )

    for src_name, name, ts, w, h in PHOTOS:
        src = RAW_DIR / src_name
        if not src.is_file():
            print(f"[FAIL] Falta origen foto: {src}", file=sys.stderr)
            return 1
        stem = OUT_IMG_DIR / name
        export_image_trio(src, stem, ts, w, h)
        print(
            f"[OK]   {name}.{{avif,webp,jpg}} "
            f"({stem.with_suffix('.avif').stat().st_size // 1024}KB / "
            f"{stem.with_suffix('.webp').stat().st_size // 1024}KB / "
            f"{stem.with_suffix('.jpg').stat().st_size // 1024}KB)",
            flush=True,
        )

    print(f"[DONE] Total 6 MP4: {total_video_bytes / (1024 * 1024):.2f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
