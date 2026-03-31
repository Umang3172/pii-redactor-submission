import collections 
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt

prs = Presentation()

# Slide 1: Title
title_slide_layout = prs.slide_layouts[0]
slide1 = prs.slides.add_slide(title_slide_layout)
title = slide1.shapes.title
subtitle = slide1.placeholders[1]

title.text = "Enterprise Data Privacy: PII Redactor Agent"
subtitle.text = "Built with Google ADK, Gemini, and Cloud Run\nBy Umang Singh"

# Slide 2: Project Overview
bullet_slide_layout = prs.slide_layouts[1]
slide2 = prs.slides.add_slide(bullet_slide_layout)
shapes = slide2.shapes

title_shape = shapes.title
body_shape = shapes.placeholders[1]

title_shape.text = "Project Overview"
tf = body_shape.text_frame

p = tf.add_paragraph()
p.text = "Problem: Enterprise data streams contain sensitive Personally Identifiable Information (PII) that must be strictly scrubbed to meet GDPR/CCPA compliance."
p.level = 0

p = tf.add_paragraph()
p.text = "Solution: A single-purpose, highly focused AI Agent using the Google Agent Development Kit (ADK)."
p.level = 0

p = tf.add_paragraph()
p.text = "Tech Stack:"
p.level = 0

p = tf.add_paragraph()
p.text = "google.adk Python framework for modular agent generation"
p.level = 1

p = tf.add_paragraph()
p.text = "Gemini 2.5 Flash for rapid and accurate text inference"
p.level = 1

p = tf.add_paragraph()
p.text = "FastAPI implementation for HTTP endpoint exposure"
p.level = 1

# Slide 3: Deployment & Outcomes
slide3 = prs.slides.add_slide(bullet_slide_layout)
shapes = slide3.shapes

title_shape = shapes.title
body_shape = shapes.placeholders[1]

title_shape.text = "Deployment & Outcomes"
tf = body_shape.text_frame

p = tf.add_paragraph()
p.text = "Architecture:"
p.level = 0

p = tf.add_paragraph()
p.text = "Containerized via Docker and executed using adk api_server"
p.level = 1

p = tf.add_paragraph()
p.text = "Deployed serverless on Google Cloud Run for high scalability"
p.level = 1

p = tf.add_paragraph()
p.text = "Outcomes:"
p.level = 0

p = tf.add_paragraph()
p.text = "Scalable redaction pipeline identifying names, emails, and addresses"
p.level = 1

p = tf.add_paragraph()
p.text = "Successfully masks PII while preserving pure textual intent"
p.level = 1

prs.save('presentation.pptx')
print("Successfully generated presentation.pptx")
