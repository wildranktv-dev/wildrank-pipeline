"""Portuguese audio track for a Hoot & Zip duel (owner, 13/12/2026: "deixe opção de áudio em português").

The same character voices speak `text_pt` (ElevenLabs v3, language pt); every Portuguese line is placed at the start
of its English line and sped up (up to 1.45x) when it would run past the next line, so the dub keeps the video's
timing and lip-sync beats. Mixed with the episode's own music/SFX track and cut to the video length.

usage: python cartoon/dub_pt.py <episode.json> <en_timeline.json> <sfx.wav> <video.mp4> <out.m4a> <work_dir>
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import voices  # noqa: E402

SR = voices.SR


def read(p):
    with wave.open(str(p)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        return a if w.getnchannels() == 1 else a.reshape(-1, w.getnchannels()).mean(1)


def main(ep_path, tl_path, sfx, video, out, work):
    ep = json.loads(Path(ep_path).read_text())
    tl = json.loads(Path(tl_path).read_text())
    work = Path(work); work.mkdir(parents=True, exist_ok=True)
    pt = dict(ep, slug=ep["slug"] + "-pt", language="pt")
    pt["lines"] = [dict(l, text=l.get("text_pt", l.get("text", ""))) if l.get("who") else l for l in ep["lines"]]
    pj = work / "ep_pt.json"; pj.write_text(json.dumps(pt, ensure_ascii=False))
    voices.main(str(pj), str(work))
    clips = work / f"_{pt['slug']}"
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]).strip())
    mix = np.zeros(int((total + 1) * SR), np.float32)
    for i, (ln, it) in enumerate(zip(ep["lines"], tl)):
        if not ln.get("who"):
            continue
        wav = clips / f"l{i:02d}.wav"
        nxt = tl[i + 1]["start"] if i + 1 < len(tl) else total - 0.3
        slot = max(0.4, nxt - it["start"] - 0.05)
        a = read(wav)
        if len(a) / SR > slot:
            k = min(1.45, len(a) / SR / slot)
            fast = work / f"f{i:02d}.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", f"atempo={k:.3f}", "-ar", str(SR), "-ac", "1", str(fast)], check=True)
            a = read(fast)
            print(f"line {i}: pt {len(a) / SR * k:.2f}s > slot {slot:.2f}s, x{k:.2f}")
        s = int(it["start"] * SR); e = min(len(mix), s + len(a))
        mix[s:e] += a[: e - s]
    fx = read(sfx)
    n = min(len(mix), len(fx)); mix[:n] += fx[:n]
    raw = work / "dub_pt.wav"
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "160k", out], check=True)
    print("dub", out, f"{total:.1f}s")


if __name__ == "__main__":
    main(*sys.argv[1:7])
