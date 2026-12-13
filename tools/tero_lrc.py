"""Export StemLab lines to Tero Subtitler's fixed-width Karaoke LRC dialect."""
import argparse
import re
from pathlib import Path

import soundfile as sf
from stemlab import combined_lrc


def render(lines, rate, frames):
    def stamp(frame):
        # Round once on the source clock, including carries into the next minute.
        cs = (200 * frame + rate) // (2 * rate)
        if cs >= 600000:
            raise ValueError("Tero 1.0.1.9 accepts only two minute digits")
        return f"[{cs // 6000:02}:{cs // 100 % 60:02}.{cs % 100:02}]"

    rows = []
    for i, line in enumerate(lines):
        start, end = line["start_frame"], line["end_frame"]
        if not 0 <= start < end <= frames or (i and start < lines[i-1]["end_frame"]):
            raise ValueError(f"Invalid or overlapping line {i+1}")
        rows.append(stamp(start) + line["text"])
        # Tero takes the end from the very next physical row, including blank cues.
        if i+1 == len(lines) or stamp(end) != stamp(lines[i+1]["start_frame"]):
            rows.append(stamp(end))
    text = "\r\n".join(rows) + "\r\n"
    verify(text, lines, rate, frames)
    return text


def verify(text, lines, rate, frames):
    # StemLab alone also accepts 3/6 decimals. Check Tero's stricter reader first.
    rows = text.splitlines()
    if not rows or rows[-1][10:] or any(
        not re.match(r"^\[[0-9]{2}:[0-5][0-9]\.[0-9]{2}\]", row) for row in rows
    ):
        raise ValueError("Expected [mm:ss.cc] on every row and an explicit final clear")
    parsed, words = combined_lrc.parse(text, rate, frames)
    if words or [l["text"] for l in parsed] != [l["text"] for l in lines]:
        raise ValueError("Line inventory changed or word tags remain")
    error = max(abs(a[k]-b[k]) for a,b in zip(lines, parsed)
                for k in ("start_frame", "end_frame"))
    if error > (rate + 100) // 200:
        raise ValueError("Timing error exceeds nearest-centisecond precision")
    return error * 1000 / rate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--master", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    audio = sf.info(args.master)
    clock = audio.samplerate, audio.frames
    lines, _ = combined_lrc.parse(args.source.read_text(encoding="utf-8-sig"), *clock)
    data = render(lines, *clock).encode("utf-8")
    if args.output.suffix.lower() != ".lrc":
        parser.error("Choose a new .lrc path")
    with args.output.open("xb") as f:
        f.write(data)
    error = verify(args.output.read_text(encoding="utf-8"), lines, *clock)
    print(f"{len(lines)} lines, maximum rounding change {error:.3f} ms")


if __name__ == "__main__":
    main()
