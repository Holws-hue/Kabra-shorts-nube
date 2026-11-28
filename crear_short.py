#!/usr/bin/env python3
"""Genera un Short vertical de KABRA usando solamente gameplay real y FFmpeg."""
from __future__ import annotations
import json, os, random, shutil, subprocess, sys, tempfile
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
VIDEOS = ROOT / "01_VIDEOS_DEL_JUEGO"
OUTPUT = ROOT / "02_SHORTS_LISTOS"
WIDTH, HEIGHT = 720, 1280
EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v"}
FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")

def command(args):
    p = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if p.returncode:
        raise RuntimeError("FFmpeg fallo:\n" + "\n".join(p.stderr.splitlines()[-15:]))
    return p.stdout

def inspect_video(path):
    data = json.loads(command([FFPROBE, "-v", "error",
        "-show_entries", "format=duration:stream=codec_type", "-of", "json", str(path)]))
    seconds = float(data.get("format", {}).get("duration") or 0)
    audio = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
    return seconds, audio

def get_font(size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def center(draw, text, y, size, color, max_width=650):
    while size > 18:
        f = get_font(size)
        bbox = draw.textbbox((0, 0), text, font=f, stroke_width=2)
        if bbox[2] - bbox[0] <= max_width:
            break
        size -= 2
    draw.text((WIDTH/2, y), text, font=f, anchor="mm", fill=color,
              stroke_width=2, stroke_fill=(0, 0, 0, 255))

def make_overlay(dest, scene, web):
    canvas = Image.new("RGBA", (WIDTH, HEIGHT), (0,0,0,0))
    d = ImageDraw.Draw(canvas, "RGBA")
    white=(255,255,255,255)
    gold=(250,203,81,255)
    d.rounded_rectangle((23,40,697,207), radius=26,
                        fill=(5,5,9,230), outline=gold, width=3)
    d.rounded_rectangle((52,52,668,97), radius=12, fill=(172,20,37,255))
    center(d, "KABRA ONLINE", 76, 30, white)
    center(d, scene["titulo"], 148, 54, gold)
    d.rounded_rectangle((25,870,695,981), radius=20,
                        fill=(10,8,15,232), outline=(210,30,45,255), width=3)
    center(d, scene["subtitulo"], 922, 39, white)
    d.rounded_rectangle((42,995,678,1086), radius=20,
                        fill=(155,18,31,244), outline=gold, width=3)
    center(d, web, 1040, 56, gold)
    center(d, "MU ONLINE  |  S6 EP3  |  JUGA GRATIS", 1120, 25, white)
    canvas.save(dest)

def render_part(src, start, seconds, has_audio, overlay, dest, crf):
    vf = ("[0:v]split=2[rawbg][rawfg];"
          "[rawbg]scale=720:1280:force_original_aspect_ratio=increase,"
          "crop=720:1280,boxblur=18:2,eq=brightness=-0.12[bg];"
          "[rawfg]scale=690:760:force_original_aspect_ratio=decrease[fg];"
          "[bg][fg]overlay=(W-w)/2:(H-h)/2:format=auto[base];"
          "[base][1:v]overlay=0:0:format=auto,format=yuv420p[v]")
    args = [FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
            "-ss", str(start), "-i", str(src), "-loop", "1", "-i", str(overlay)]
    if not has_audio:
        args += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    args += ["-filter_complex", vf, "-map", "[v]",
             "-map", "0:a:0" if has_audio else "2:a:0",
             "-t", str(seconds), "-r", "30", "-c:v", "libx264",
             "-preset", "veryfast", "-crf", str(crf), "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2",
             "-movflags", "+faststart", str(dest)]
    command(args)

def main():
    if not FFMPEG or not FFPROBE:
        raise RuntimeError("Falta FFmpeg/FFprobe en el sistema.")
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    scenes = cfg["escenas"]
    seconds = int(cfg.get("segundos_por_escena", 4))
    if not 2 <= seconds <= 15:
        raise ValueError("segundos_por_escena debe ser entre 2 y 15.")
    VIDEOS.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)
    available = []
    for path in sorted(VIDEOS.iterdir()):
        if not path.is_file() or path.suffix.lower() not in EXTS:
            continue
        try:
            duration, has_audio = inspect_video(path)
            if duration > seconds + 0.2:
                available.append((path, duration, has_audio))
            else:
                print("Video demasiado corto:", path.name)
        except Exception as e:
            print("Video omitido:", path.name, str(e)[:130])
    if not available:
        raise RuntimeError("Falta un video real de KABRA: subi un MP4 de al menos 5 segundos a 01_VIDEOS_DEL_JUEGO.")
    variant = int(os.getenv("KABRA_VARIANT", "0"))
    crf = max(16, min(32, int(cfg.get("calidad_crf", 24))))
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    outfile = OUTPUT / ("KABRA_SHORT_" + stamp + ".mp4")
    with tempfile.TemporaryDirectory(prefix="kabra_") as tmp:
        work = Path(tmp)
        parts = []
        for idx, scene in enumerate(scenes):
            src, duration, audio = available[(idx + variant) % len(available)]
            maxstart = max(0.0, duration - seconds - 0.1)
            portion = ((idx + 0.5) / len(scenes) + (variant % 11) * 0.09) % 1.0
            start = round(maxstart * portion, 2)
            overlay = work / ("overlay_%02d.png" % idx)
            part = work / ("clip_%02d.mp4" % idx)
            make_overlay(overlay, scene, cfg.get("web", "MUKABRA.COM"))
            print(f"Escena {idx+1}/{len(scenes)}: {src.name} ({start}s)", flush=True)
            render_part(src, start, seconds, audio, overlay, part, crf)
            parts.append(part)
        playlist = work / "concat.txt"
        playlist.write_text("".join("file '" + p.as_posix().replace("'", "'\\''") + "'\n" for p in parts), encoding="utf-8")
        joined = work / "joined.mp4"
        command([FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
                 "-f", "concat", "-safe", "0", "-i", str(playlist),
                 "-c", "copy", "-movflags", "+faststart", str(joined)])
        music = ROOT / "musica.mp3"
        if music.is_file():
            command([FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
                     "-i", str(joined), "-stream_loop", "-1", "-i", str(music),
                     "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:weights=1 0.2:normalize=0[a]",
                     "-map", "0:v:0", "-map", "[a]", "-c:v", "copy",
                     "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(outfile)])
        else:
            shutil.copy2(joined, outfile)
    print("VIDEO GENERADO:", outfile)
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print("ERROR KABRA:", str(error), file=sys.stderr)
        sys.exit(1)
