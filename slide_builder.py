
from pptx import Presentation

def build_ppt(slides, output):
    prs = Presentation()
    layout = prs.slide_layouts[1]
    for s in slides:
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = s['title']
        slide.shapes.placeholders[1].text = '\n'.join(s['bullets'])
        slide.notes_slide.notes_text_frame.text = s['notes']
    prs.save(output)
