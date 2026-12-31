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

def create_english_literature_guide():
    """Create English Literature guide"""
    doc = SimpleDocTemplate("english_literature_notes.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24,
                                textColor=colors.HexColor('#2c3e50'), spaceAfter=30, alignment=TA_CENTER)
    story.append(Paragraph("GCSE English Literature Study Guide", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    intro_style = ParagraphStyle('Intro', parent=styles['BodyText'], fontSize=11, alignment=TA_JUSTIFY)
    
    content = """<b>Assessment:</b> Paper 1: Shakespeare + 19th Century Novel (1h 45m, 40%) | Paper 2: Modern Text + Poetry (2h 15m, 60%)<br/><br/>
    
    <b>Shakespeare:</b> Macbeth, Romeo and Juliet. Analyze language (metaphors, imagery), structure (5 acts), characters, themes (power, love), context<br/><br/>
    
    <b>19th Century:</b> Christmas Carol, Jane Eyre, Frankenstein. Victorian context, narration, symbolism, themes (injustice, redemption)<br/><br/>
    
    <b>Modern Text:</b> Inspector Calls, Blood Brothers. 20th century context, dramatic techniques, themes (responsibility, class)<br/><br/>
    
    <b>Poetry:</b> Love/Relationships, Power/Conflict. Techniques (metaphor, alliteration), structure (rhyme, rhythm), forms (sonnet, free verse). Compare using: similarly, whereas, in contrast<br/><br/>
    
    <b>Essay (PETAL):</b> Point, Evidence (quote), Technique, Analysis, Link to context<br/><br/>
    
    <b>AOs:</b> AO1 Ideas/quotes (12), AO2 Language/structure (12), AO3 Context (6), AO4 Comparison (4)<br/><br/>
    
    <b>Quotations:</b> Learn 10-15 key quotes per text. Use flashcards. Practice embedding<br/><br/>
    
    <b>Exam Tips:</b> Plan 5 mins, write topic sentences, avoid retelling, use sophisticated vocabulary, zoom on words"""
    
    story.append(Paragraph(content, intro_style))
    doc.build(story)
    print("✓ English Literature guide created")

def create_history_guide():
    """Create History guide"""
    doc = SimpleDocTemplate("history_complete_guide.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24,
                                textColor=colors.HexColor('#2c3e50'), spaceAfter=30, alignment=TA_CENTER)
    story.append(Paragraph("GCSE History Complete Revision Guide", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    intro_style = ParagraphStyle('Intro', parent=styles['BodyText'], fontSize=11, alignment=TA_JUSTIFY)
    
    content = """<b>Papers:</b> P1 Thematic + Historic environment | P2 Period study | P3 Modern depth + Sources<br/><br/>
    
    <b>Skills:</b> Causation (short/long-term, links, PESR), Consequence (immediate/long-term), Change & Continuity (pace, extent), Significance (impact, people affected)<br/><br/>
    
    <b>Source Analysis (NOP):</b> Nature (type, primary/secondary), Origin (who, when, where), Purpose (why, audience). Content analysis, Utility, Reliability<br/><br/>
    
    <b>Topics:</b> Medieval England (Norman Conquest, Black Death), Elizabethan (Armada, exploration), Industrial Revolution (factories, transport, reforms), WWI (MAIN causes, trenches, Versailles), Interwar (League of Nations, Depression, dictators), WWII (causes, Holocaust, home front), Cold War (Berlin, Cuba, Vietnam), Nazi Germany (rise, control, persecution)<br/><br/>
    
    <b>Essays:</b> Use PEEL structure, specific evidence (dates, names), analytical language, link factors, sustained focus, make judgements<br/><br/>
    
    <b>Command Words:</b> Describe (state), Explain (reasons), Assess (judgement), How far (argument + counter)<br/><br/>
    
    <b>Exam:</b> Highlight commands, plan 5 mins, time = marks + 25%. Levels 1-4 (simple → complex analysis)<br/><br/>
    
    <b>Revision:</b> Mind maps, flashcards, mnemonics (MAIN), spaced repetition, chronological organization"""
    
    story.append(Paragraph(content, intro_style))
    doc.build(story)
    print("✓ History guide created")

def create_mathematics_revision_guide():
    """Create Mathematics guide"""
    doc = SimpleDocTemplate("mathematics_revision_guide.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24,
                                textColor=colors.HexColor('#2c3e50'), spaceAfter=30, alignment=TA_CENTER)
    story.append(Paragraph("GCSE Mathematics Quick Revision", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    intro_style = ParagraphStyle('Intro', parent=styles['BodyText'], fontSize=10, alignment=TA_JUSTIFY)
    
    content = """<b>Area:</b> Rectangle (l×w), Triangle (½bh), Circle (πr²), Trapezium (½(a+b)h). <b>Perimeter:</b> Circle = 2πr<br/><br/>
    
    <b>Volume:</b> Cuboid (l×w×h), Prism (area×length), Cylinder (πr²h), Pyramid (⅓×base×h), Cone (⅓πr²h), Sphere (4⁄3πr³)<br/><br/>
    
    <b>Algebra:</b> Gradient = (y₂-y₁)/(x₂-x₁) | y=mx+c | Quadratic: x = (-b±√(b²-4ac))/2a | a²-b²=(a+b)(a-b)<br/><br/>
    
    <b>Percentages:</b> Find x% of y: (x/100)×y | Change: (change/original)×100 | Multiplier: 1±(percentage/100)<br/><br/>
    
    <b>Powers:</b> aᵐ×aⁿ=aᵐ⁺ⁿ | aᵐ÷aⁿ=aᵐ⁻ⁿ | (aᵐ)ⁿ=aᵐⁿ | a⁰=1 | a⁻ⁿ=1/aⁿ | a^½=√a<br/><br/>
    
    <b>Expanding:</b> a(b+c)=ab+ac | (a+b)(c+d)=ac+ad+bc+bd | (a+b)²=a²+2ab+b²<br/><br/>
    
    <b>Angles:</b> Straight line=180°, Triangle=180°, Quadrilateral=360°, Round point=360°<br/><br/>
    
    <b>Circle Theorems:</b> Semicircle=90°, Same segment equal, Cyclic quad opposite=180°, Center=2×circumference, Tangent⊥radius<br/><br/>
    
    <b>Pythagoras:</b> a²+b²=c² | <b>Trig:</b> SOH CAH TOA | sin θ=opp/hyp, cos θ=adj/hyp, tan θ=opp/adj<br/><br/>
    
    <b>Sine Rule:</b> a/sinA = b/sinB = c/sinC | <b>Cosine Rule:</b> a²=b²+c²-2bc cosA<br/><br/>
    
    <b>Stats:</b> Mean=sum/n, Median=middle, Mode=most common, Range=highest-lowest<br/><br/>
    
    <b>Probability:</b> P(event)=favorable/total | P(A and B)=P(A)×P(B) if independent<br/><br/>
    
    <b>Exam Tips:</b> Check calculator (degrees), show working, check units, 1.5 mins/mark, don't round early. Foundation=Grades 1-5, Higher=Grades 4-9"""
    
    story.append(Paragraph(content, intro_style))
    doc.build(story)
    print("✓ Mathematics guide created")

def create_science_notes():
    """Create Science notes"""
    doc = SimpleDocTemplate("science_study_notes.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24,
                                textColor=colors.HexColor('#2c3e50'), spaceAfter=30, alignment=TA_CENTER)
    story.append(Paragraph("GCSE Science Study Notes", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    intro_style = ParagraphStyle('Intro', parent=styles['BodyText'], fontSize=10, alignment=TA_JUSTIFY)
    
    content = """<b>BIOLOGY</b><br/>
    <b>Cells:</b> Animal (nucleus, cytoplasm, membrane, mitochondria, ribosomes) | Plant (+ cell wall, chloroplasts, vacuole). Mitosis (2 identical), Meiosis (4 gametes). Stem cells (undifferentiated)<br/><br/>
    
    <b>Digestion:</b> Mouth (amylase), Stomach (protease, HCl), Small intestine (lipase, absorption), Liver (bile). Enzymes: Carbohydrase (starch→sugars), Protease (proteins→amino acids), Lipase (lipids→fatty acids+glycerol)<br/><br/>
    
    <b>Heart:</b> Double circulation. Arteries (thick walls, away from heart), Veins (valves, to heart), Capillaries (thin, exchange)<br/><br/>
    
    <b>Photosynthesis:</b> 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂. Factors: light, CO₂, temperature, chlorophyll<br/><br/>
    
    <b>Respiration:</b> Aerobic: C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + energy | Anaerobic: Glucose → Lactic acid (animals) or Ethanol + CO₂ (plants/yeast)<br/><br/>
    
    <b>CHEMISTRY</b><br/>
    <b>Atoms:</b> Protons (+, mass 1, nucleus), Neutrons (0, mass 1, nucleus), Electrons (-, negligible mass, shells). Shells: 2,8,8... | Atomic number = protons, Mass number = protons + neutrons<br/><br/>
    
    <b>Periodic Table:</b> Groups (vertical, same outer electrons), Periods (horizontal, same shells). Group 1 (alkali metals, reactive down), Group 7 (halogens, reactive up), Group 0 (noble gases, unreactive)<br/><br/>
    
    <b>Bonding:</b> Ionic (transfer, metal+non-metal, high mp, conduct when molten). Covalent (share, non-metals, low mp, don't conduct). Metallic (sea of electrons, conduct, malleable)<br/><br/>
    
    <b>Reactions:</b> Combustion (fuel+O₂→CO₂+H₂O), Oxidation (gain O₂/lose e⁻), Reduction (lose O₂/gain e⁻), Neutralization (acid+base→salt+water)<br/><br/>
    
    <b>Acids:</b> pH&lt;7 (H⁺ ions), Alkalis pH&gt;7 (OH⁻ ions). Acid+metal→salt+H₂ | Acid+carbonate→salt+H₂O+CO₂<br/><br/>
    
    <b>PHYSICS</b><br/>
    <b>Forces:</b> Speed=distance/time | Acceleration=Δv/t | F=ma | W=mg | Work=F×d | Power=E/t or W/t<br/><br/>
    
    <b>Newton's Laws:</b> 1) Constant velocity unless force acts 2) F=ma 3) Equal opposite reaction<br/><br/>
    
    <b>Energy:</b> KE=½mv² | GPE=mgh | EPE=½ke² | Efficiency=(useful/total)×100%<br/><br/>
    
    <b>Electricity:</b> Q=It | V=IR | P=IV | P=I²R | E=Pt | E=QV. Series (I same, V shared), Parallel (V same, I splits)<br/><br/>
    
    <b>Mains:</b> Live (brown, 230V), Neutral (blue, 0V), Earth (green/yellow, safety). AC, 230V, 50Hz<br/><br/>
    
    <b>Waves:</b> v=fλ | f=1/T. Transverse (⊥ vibrations: light, water), Longitudinal (∥ vibrations: sound)<br/><br/>
    
    <b>EM Spectrum:</b> Radio → Microwave → Infrared → Visible → UV → X-ray → Gamma (increasing frequency). All 3×10⁸ m/s in vacuum<br/><br/>
    
    <b>Exam Tips:</b> State (no explanation), Describe (what happens), Explain (what+why with 'because'), Calculate (formula+substitution+unit). 6-mark: plan, use terminology, structure logically"""
    
    story.append(Paragraph(content, intro_style))
    doc.build(story)
    print("✓ Science notes created")

# Main execution
if __name__ == "__main__":
    print("\nGenerating GCSE revision guides...")
    print("=" * 50)
    
    try:
        create_art_and_design_guide()
        create_computer_science_guide()
        create_english_literature_guide()
        create_history_guide()
        create_mathematics_revision_guide()
        create_science_notes()
        
        print("=" * 50)
        print("\n✅ All revision guides generated successfully!")
        print("\nFiles created:")
        print("  • art_and_design_portfolio.pdf")
        print("  • computer_science_essentials.pdf")
        print("  • english_literature_notes.pdf")
        print("  • history_complete_guide.pdf")
        print("  • mathematics_revision_guide.pdf")
        print("  • science_study_notes.pdf")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

