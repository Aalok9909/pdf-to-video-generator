
from gtts import gTTS
from PIL import Image, ImageDraw
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

def build_video(slides, output):
    clips = []
    for i, s in enumerate(slides):
        img = Image.new('RGB', (1280,720), '#F4F6F8')
        d = ImageDraw.Draw(img)
        d.text((60,80), s['title'], fill='black')
        d.text((60,200), s['bullets'][0], fill='black')
        img_path = f'slide_{i}.png'
        img.save(img_path)

        audio_path = f'audio_{i}.mp3'
        gTTS(s['notes']).save(audio_path)

        clip = ImageClip(img_path).set_audio(AudioFileClip(audio_path))
        clip = clip.set_duration(AudioFileClip(audio_path).duration)
        clips.append(clip)

    final = concatenate_videoclips(clips, method='compose')
    final.write_videofile(output, fps=24)
