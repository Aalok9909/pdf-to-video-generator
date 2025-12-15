
import argparse, os
from pdf_reader import extract_text
from summarizer import summarize_to_slides
from slide_builder import build_ppt
from video_builder import build_video

parser = argparse.ArgumentParser()
parser.add_argument('--input', required=True)
parser.add_argument('--outdir', default='output')
args = parser.parse_args()

os.makedirs(args.outdir, exist_ok=True)

text = extract_text(args.input)
slides = summarize_to_slides(text)

build_ppt(slides, os.path.join(args.outdir, "slides.pptx"))
build_video(slides, os.path.join(args.outdir, "video.mp4"))

print("Done")
