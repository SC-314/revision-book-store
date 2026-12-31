from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors

def create_art_and_design_guide():
    """Create comprehensive Art and Design Portfolio guide"""
    doc = SimpleDocTemplate("art_and_design_portfolio.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24, 
                                textColor=colors.HexColor('#2c3e50'), spaceAfter=30, alignment=TA_CENTER)
    story.append(Paragraph("GCSE Art & Design Portfolio Guide", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Introduction
    intro_style = ParagraphStyle('Intro', parent=styles['BodyText'], fontSize=11, alignment=TA_JUSTIFY)
    intro_text = """This comprehensive guide will help you create an outstanding GCSE Art and Design portfolio. 
    Remember, your portfolio is a visual record of your creative journey and should demonstrate your skills, 
    ideas, and artistic development throughout your course."""
    story.append(Paragraph(intro_text, intro_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Assessment Objectives
    heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=16, 
                                   textColor=colors.HexColor('#3498db'), spaceAfter=12)
    story.append(Paragraph("Assessment Objectives (AOs)", heading_style))
    
    ao_data = [
        ['AO', 'Description', 'Weight'],
        ['AO1', 'Develop ideas through investigations', '25%'],
        ['AO2', 'Refine work by exploring ideas', '25%'],
        ['AO3', 'Record ideas and observations', '25%'],
        ['AO4', 'Present meaningful response', '25%']
    ]
    
    t = Table(ao_data, colWidths=[0.7*inch, 4*inch, 0.8*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(t)
    story.append(Spacer(1, 0.3*inch))
    
    content = """<b>Portfolio Structure:</b><br/>
    • Research and investigation (artist studies)<br/>
    • Development of ideas (mind maps, mood boards)<br/>
    • Experimentation with media<br/>
    • Recording observations (drawings, photos)<br/>
    • Refinement of ideas<br/>
    • Final outcome with presentation<br/><br/>
    
    <b>Artist Research Tips:</b><br/>
    Analyze critically: visual analysis, personal response, links to your work, historical context.<br/><br/>
    
    <b>Recommended Artists by Theme:</b><br/>
    • Portraits: Lucian Freud, Frida Kahlo, Chuck Close<br/>
    • Landscapes: David Hockney, Georgia O'Keeffe<br/>
    • Abstract: Kandinsky, Rothko<br/><br/>
    
    <b>Media to Explore:</b><br/>
    Drawing (pencil, charcoal, ink), Painting (watercolor, acrylic), Printmaking, 
    Photography, Digital art<br/><br/>
    
    <b>Effective Annotation:</b><br/>
    Include: What you did, Why you made decisions, How successful it was, 
    Links to artists, Future development<br/><br/>
    
    <b>Presentation Tips:</b><br/>
    • High-quality photographs of 3D work<br/>
    • Neat mounting with consistent borders<br/>
    • Clear, legible annotations<br/>
    • Visual flow through pages<br/>
    • Variety in layout<br/><br/>
    
    <b>Common Mistakes to Avoid:</b><br/>
    × Copying without development<br/>
    × Minimal annotation<br/>
    × Lack of experimentation<br/>
    × Poor photographs<br/>
    × No clear link to final outcome<br/><br/>
    
    <b>Final Tips:</b><br/>
    Work consistently, take process photos, ask for feedback, visit galleries, 
    keep a sketchbook, be authentic, show risk-taking"""
    
    story.append(Paragraph(content, intro_style))
    
    doc.build(story)
    print("✓ Art and Design Portfolio guide created")

def create_computer_science_guide():
    """Create comprehensive Computer Science guide"""
    doc = SimpleDocTemplate("computer_science_essentials.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24,
                                textColor=colors.HexColor('#2c3e50'), spaceAfter=30, alignment=TA_CENTER)
    story.append(Paragraph("GCSE Computer Science Essentials", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    intro_style = ParagraphStyle('Intro', parent=styles['BodyText'], fontSize=11, alignment=TA_JUSTIFY)
    heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=16,
                                   textColor=colors.HexColor('#27ae60'), spaceAfter=12)
    
    content = """<b>Exam Structure:</b><br/>
    Paper 1: Algorithms & Programming (1h 30m, 50%)<br/>
    Paper 2: Data, Systems, Networks (1h 30m, 50%)<br/><br/>
    
    <b>1. Algorithms & Computational Thinking:</b><br/>
    • Algorithm: Step-by-step procedure<br/>
    • Pseudocode & Flowcharts<br/>
    • Decomposition, Abstraction, Pattern recognition<br/>
    • Linear Search vs Binary Search<br/>
    • Bubble Sort, Merge Sort, Insertion Sort<br/><br/>
    
    <b>2. Programming Fundamentals:</b><br/>
    Data Types: Integer, Float, String, Boolean, Character<br/>
    Operators: +, -, *, /, //, %, ** | ==, !=, &lt;, &gt;, &lt;=, &gt;= | AND, OR, NOT<br/>
    Selection: IF-THEN-ELSE statements<br/>
    Iteration: FOR loops, WHILE loops, DO UNTIL<br/><br/>
    
    <b>3. Data Structures:</b><br/>
    • Arrays: 1D and 2D (fixed size, same type)<br/>
    • Records: Multiple fields, different types<br/>
    • File Handling: OPEN, READ, WRITE, CLOSE<br/><br/>
    
    <b>4. Data Representation:</b><br/>
    Binary: Base-2 (powers of 2)<br/>
    Units: Bit, Nibble, Byte, KB, MB, GB, TB<br/>
    Hexadecimal: Base-16 (0-9, A-F)<br/>
    ASCII: 7-bit (128 chars), Unicode: 16/32-bit<br/>
    Images: Resolution, Color depth, File size = width × height × depth<br/>
    Sound: Sample rate, Bit depth<br/><br/>
    
    <b>5. Computer Systems:</b><br/>
    CPU: Control Unit, ALU, Cache, Registers<br/>
    RAM: Volatile, fast | ROM: Non-volatile, boot instructions<br/>
    Storage: HDD (magnetic), SSD (flash), Optical, Cloud<br/>
    OS: User interface, Memory management, File management, Security<br/><br/>
    
    <b>6. Networks & Security:</b><br/>
    LAN: Small area | WAN: Large area<br/>
    Topologies: Star, Bus, Mesh<br/>
    Protocols: TCP/IP, HTTP/HTTPS, FTP, SMTP<br/>
    IP addresses, DNS, MAC addresses<br/><br/>
    
    Threats: Malware, Phishing, Brute force, SQL injection<br/>
    Protection: Firewalls, Encryption, Authentication, Updates<br/><br/>
    
    <b>7. Legislation:</b><br/>
    • Data Protection Act<br/>
    • Computer Misuse Act<br/>
    • Copyright Act<br/><br/>
    
    <b>Exam Tips:</b><br/>
    Read carefully, show working, practice pseudocode, time management (1 min/mark)"""
    
    story.append(Paragraph(content, intro_style))
    doc.build(story)
    print("✓ Computer Science guide created")
