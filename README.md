# JNTU-GV R23 ECE Study Guide Generator

Python scripts and figure generators for producing technical diagrams and printable PDF study guides across JNTU-GV R23 B.Tech ECE subjects.

## Covered Subjects

- Microwave Engineering and Optical Communications (MEOC)
- Digital Image and Video Processing (DIVP)
- E-Waste Management (EWM)
- RADAR Engineering (RE)

## Usage

Install Python dependencies for PDF and diagram rendering (matplotlib, pillow, reportlab/weasyprint depending on the script), then run:

```bash
python generate_accurate_textbook_diagrams.py
python generate_all_subject_pdfs.py
```

Generated diagrams are saved under generated_diagrams/ and compiled study guides under generated_pdfs/.
