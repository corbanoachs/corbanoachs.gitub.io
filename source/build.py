"""Build the static portfolio pages from the case studies below."""
from html import escape
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent

PROJECTS = [
    {
        "slug": "air-filtration", "title": "Air filtration prototype", "category": "Design & prototyping",
        "course": "ETECH-100 · Impacts of Engineering",
        "summary": "An Engineers Without Borders course project that took an Arduino-based filtration concept from the lab bench to UW–Stout’s STEMM Expo.",
        "image": ("expo-prototype.webp", "Cutaway filtration prototype on display at the STEMM Expo"),
        "sections": [
            ("Research and concept selection", "I researched waste challenges in Ladywood, Birmingham, UK, for the Engineers Without Borders design challenge. During team brainstorming, I proposed a filtration system for waste incineration. Our team selected that concept and built a scale model to demonstrate it."),
            ("My contribution to the build", "I sourced the materials online, including the water vaporizer and 3M particulate filters. I cut the PVC tubing and trimmed wire mesh for the first screening stage. A teammate built the chamber from folded foam-board strips lined with felt. I made openings for the sensor and wiring, then wired the Arduino, fan, and gas sensor. We used AI to generate the Arduino code, as permitted by the instructor."),
            ("Design documentation", "I helped complete many of the team’s weekly design forms, worksheets, and spreadsheets. At the end of the semester, we compiled the research, concept selection, materials, and build plans into a team technical report."),
            ("What the prototype showed", "We presented a cutaway version at UW–Stout’s STEMM Expo so visitors could see the vapor move through the chamber. My original idea was to add a small amount of dirt to the vapor to represent particulate matter, but it didn’t work reliably. The cutaway demonstrated the flow path. Filtration effectiveness would need to be measured separately."),
        ],
        "gallery": [
            ("chamber.webp", "Early chamber setup on the lab bench"),
            ("filter.webp", "Fabric, screen, and filter materials during fabrication"),
            ("simulation.webp", "Arduino fan-control circuit simulation"),
            ("breadboard.webp", "Physical Arduino and breadboard prototype"),
            ("expo-prototype.webp", "Cutaway prototype at the STEMM Expo"),
            ("expo-team.webp", "Project team at the STEMM Expo"),
        ],
        "file": ("stemm-expo-presentation.pdf", "View design review slides"),
    },
    {
        "slug": "hammer", "title": "Machined hammer", "category": "Manual machining",
        "course": "Manufacturing coursework",
        "summary": "A machining project documented with prints for the hammer head and handle.",
        "image": ("shop-hammer.webp", "Finished machined hammer"), "shop_photo": "hammer",
        "gallery_title": "Hammer components",
        "gallery_kind": "shop",
        "gallery": [("shop-hammer-components.webp", "Hammer head, handle, and end pieces laid out before assembly")],
        "sections": [
            ("Drawing and fabrication", "The technical drawings document the head and handle. They show how the individual components fit together and provide the dimensions for fabrication."),
        ],
        "file": ("hammer-technical-drawing.pdf", "View hammer technical drawings"),
    },
    {
        "slug": "fred", "title": "FRED drinking bird assembly", "category": "CAD & visualization", "course": "ETECH-201 · Communication of Engineering Design",
        "summary": "A team-designed drinking bird assembly documented with SolidWorks drawings, a render, and an animated motion study.",
        "image": ("fred-render.webp", "Finished FRED render showing the drinking bird and cup"),
        "drawing": True,
        "video": ("fred-motion-study.mp4", "fred-motion-poster.webp", "The bird pivots on its supports and brings its beak down toward the cup."),
        "sections": [
            ("My contribution", "I modeled the bird body, connector, and hat. My teammate modeled the base, legs, and cup. I also prepared the assembly drawing and used SolidWorks Visualize to present the tipping motion."),
            ("Assembly documentation", "The drawing includes a bill of materials, an exploded view with part callouts, and side views of the bird upright and tipped toward the cup."),
        ],
        "gallery_title": "Assembly drawing and part models",
        "gallery_kind": "cad",
        "gallery": [
            ("fred-drawing.webp", "Assembly drawing with exploded view and bill of materials"),
            ("fred-upright.webp", "Assembly in the upright position"),
            ("fred-tipped.webp", "Assembly in the tipped position"),
            ("fred-body.webp", "Bird body, upright"),
            ("fred-body-tipped.webp", "Bird body, tipped"),
            ("fred-connector.webp", "Connector connecting the body to the supports"),
            ("fred-hat.webp", "Top hat"),
            ("fred-base.webp", "Base modeled by my teammate"),
            ("fred-leg.webp", "Leg modeled by my teammate"),
            ("fred-cup.webp", "Cup modeled by my teammate"),
        ],
    },
    {
        "slug": "hockey-puck", "title": "Cast epoxy hockey puck", "category": "Plastics processing",
        "course": "ETECH-251 · Fundamentals of Plastics Materials and Processing",
        "summary": "I used a 3D-printed SolidWorks model as the pattern for a silicone mold, then cast a hockey puck in epoxy.",
        "sections": [
            ("Pattern and mold", "I modeled the puck in SolidWorks and 3D printed it. I attached a sprue to the pattern, built a mold box, and poured silicone around the pattern."),
            ("Casting", "I cut open the cured silicone mold, removed the printed pattern, and poured epoxy to produce the final puck."),
            ("Results", "The epoxy replica weighed 6.24 g compared with 3.54 g for the printed pattern. Both the diameter and height were within about 0.1 cm of the pattern. An air bubble in the mold left extra material that I trimmed and sanded off."),
            ("What I would change", "The cast stayed soft because it did not fully cure. The exact cause was unconfirmed. For another run, I would measure a fresh batch of resin and curing agent, release trapped air from the silicone before it sets, and allow the epoxy to cure fully before demolding."),
        ],
        "steps": ["SolidWorks model", "3D-printed pattern", "Silicone mold", "Epoxy casting"],
        "image": ("puck-pattern.webp", "Red 3D-printed pattern used to make the silicone mold"),
        "card_image": True,
        "gallery_title": "From CAD to casting",
        "gallery": [
            ("puck-model.webp", "Hockey puck modeled in SolidWorks"),
            ("puck-pattern.webp", "FDM-printed puck pattern"),
            ("puck-mold-box.webp", "Printed pattern and sprue set inside the mold box"),
            ("puck-silicone.webp", "Silicone mold after pouring"),
            ("puck-mold-cast.webp", "Mold with the epoxy puck visible"),
            ("puck-cast.webp", "Epoxy puck after demolding"),
        ],
        "file": ("investment-casting-lab-report.docx", "Download lab report"),
    },
    {
        "slug": "dice", "title": "Machined dice", "category": "Manual machining", "course": "Manufacturing coursework",
        "summary": "A small machining project with a drawing that shows the six faces and their pip layouts.",
        "image": ("shop-dice.webp", "Finished machined die showing its faces and recessed pips"), "shop_photo": "dice",
        "gallery_title": "Alternate view", "gallery_kind": "shop",
        "gallery": [("shop-dice-alternate.webp", "Opposite corner view showing three other faces of the die")],
        "sections": [("Technical drawing", "The drawing shows the faces of the die and the placement of the pips. It provides a reference for the geometry of the finished part.")],
        "file": ("dice-technical-drawing.pdf", "View dice technical drawing"),
    },
    {
        "slug": "cannon-model", "title": "Machined aluminum cannon model", "category": "Manual machining", "course": "Manufacturing coursework",
        "summary": "A nonfunctional aluminum display model and carriage made for a manual machining course.",
        "image": ("shop-cannon-model.webp", "Finished aluminum model on its carriage"), "shop_photo": "cannon",
        "gallery_title": "Project photos", "gallery_kind": "shop",
        "gallery": [
            ("shop-cannon-model-parts.webp", "Individual parts laid out before assembly"),
            ("shop-cannon-model-alternate.webp", "Rear three-quarter view of the assembled aluminum model"),
        ],
        "file": ("shop-cannon-technical-drawings.pdf", "View technical drawings"),
        "sections": [("Shop experience", "The project gave me practice working from a print, using manual shop equipment, and inspecting machined components.")],
    },
    {
        "slug": "sheet-metal-flower", "title": "Sheet metal flower", "category": "Sheet metal fabrication", "course": "Manufacturing coursework",
        "summary": "A fabrication project that uses formed sheet metal to create a flower.",
        "sections": [
            ("Base and stem", "I chamfered the wooden base on the mill and drilled its center hole, then turned a tapered mount from aluminum stock on the lathe. I cut the stem with a hacksaw, cleaned the surface with abrasive pads, and dressed the ends on a grinder. I drilled an end hole on the lathe and tapped it. On the mill, I used a jig to hold the stem while I drilled the hole for the leaves."),
            ("Petals and leaves", "I traced the petal pattern onto sheet metal and cut out three blanks. I fastened them together with a screw and nut, bent the individual petals into shape, and screwed the flower into the stem. For the leaves, I traced and cut the sheet metal, punched the attachment holes, set a rivet to join the leaves to the stem, and bent the leaves to their final shape."),
        ],
        "image": ("shop-flower.webp", "Finished sheet metal flower showing formed petals, leaves, and its wooden base"), "shop_photo": "flower",
        "card_photo": ("shop-flower-petals.webp", "Close-up of the layered sheet metal petals"),
        "gallery_title": "Petals and leaves", "gallery_kind": "shop",
        "gallery": [
            ("shop-flower-petals.webp", "Close-up of the layered sheet metal petals"),
            ("shop-flower-leaves.webp", "Formed leaves and stem mounted on the wooden base"),
        ],
    },
    {
        "slug": "topper-box", "title": "Sheet metal topper box", "category": "Sheet metal fabrication", "course": "Manufacturing coursework",
        "summary": "A sheet metal fabrication project that turns flat stock into a box.",
        "sections": [
            ("Fabrication process", "I marked the layout on the sheet metal with a scriber and cut the pieces using a notcher. I bent the pieces to form the box, lid, and handle. I spot-welded the box sides together and riveted the handle to the lid. I finished by making small forming adjustments to flatten the sides and clean up the shape."),
        ],
        "image": ("shop-topper-box.webp", "Finished sheet metal topper box with its lid closed"), "shop_photo": "topper",
        "gallery_title": "Inside the box",
        "gallery_kind": "shop",
        "gallery": [
            ("shop-topper-box-open.webp", "Open topper box showing the formed sides and interior"),
            ("shop-topper-box-corner.webp", "Close-up of a formed interior corner"),
            ("shop-topper-box-lid.webp", "Underside of the lid showing the handle fasteners"),
        ],
    },
    {
        "slug": "honey-jar", "title": "Honey jar and lid", "category": "CAD & visualization", "course": "SolidWorks project",
        "summary": "I measured a physical honey jar and lid, recreated both parts in SolidWorks, and made a rendering and motion study.",
        "image": ("honey-jar-render.webp", "Final render of the assembled honey jar and lid"),
        "card_image": True,
        "drawing": True,
        "video": ("honey-jar-motion.mp4", "honey-jar-render.webp", "The rendered jar tips onto its side, and the lid separates from the jar."),
        "sections": [
            ("Modeling from a physical sample", "I took dimensions from the actual jar and lid, modeled them as separate components, and combined them in a SolidWorks assembly. The CAD views show the jar opening, the lid profile, and the assembled parts."),
        ],
        "gallery_title": "Jar, lid, and assembly",
        "gallery_kind": "cad",
        "gallery": [
            ("honey-jar-body.webp", "Jar body with the lid removed"),
            ("honey-jar-lid.webp", "Lid model"),
            ("honey-jar-assembly.webp", "Jar and lid assembled in SolidWorks"),
        ],
    },
    {
        "slug": "link-motion", "title": "Chain link assembly and motion study", "category": "CAD & visualization",
        "course": "ETECH-201 · Communication of Engineering Design",
        "summary": "I modeled a four-part chain link assembly, documented it with an exploded drawing, and animated the parts in SolidWorks.",
        "image": ("chain-link-assembly.webp", "Assembled chain link with its pins in place"),
        "card_image": True,
        "drawing": True,
        "video": ("chain-link-motion.mp4", "chain-link-assembly.webp", "The animation shows the pins and link components separating from and returning to the assembled position."),
        "sections": [
            ("Assembly and drawing", "The assembly contains a double link, a single link, an alignment pin, and a second pin. The drawing identifies the components in a bill of materials and shows the assembled and exploded views, pin details, and angular positions of the moving link."),
        ],
        "gallery_title": "Assembly drawing and part models",
        "gallery_kind": "cad",
        "gallery": [
            ("chain-link-drawing.webp", "Drawing with the exploded assembly, bill of materials, and angular positions"),
            ("chain-link-double.webp", "Double link"),
            ("chain-link-single.webp", "Single link"),
            ("chain-link-alignment-pin.webp", "Alignment pin"),
            ("chain-link-pin.webp", "Pin"),
        ],
    },
    {
        "slug": "ball-collision", "title": "Ball collision experiment", "category": "Dynamics", "course": "Dynamics course project",
        "summary": "A low-cost ramp and slow-motion experiment to study momentum transfer during ball collisions.", "in_progress": True,
        "sections": [
            ("Experimental setup", "Our team made a foam-board ramp with dowel guides. We use slow-motion footage, a distance scale, and frame timing to estimate velocities before and after impact."),
            ("Analysis", "We are comparing system momentum and kinetic energy and using relative velocity along the impact line to estimate the coefficient of restitution."),
        ],
    },
    {
        "slug": "district-energy", "title": "District energy system analysis", "category": "Thermodynamics", "course": "Thermodynamics course project",
        "summary": "A comparison of UW–Stout’s district energy system and a building-level heating and cooling alternative.", "in_progress": True,
        "sections": [
            ("Scope", "Our team is comparing the systems for Fryklund Hall, Harvey Hall, and HKMC."),
            ("Modeling approach", "We use floor areas and benchmark energy-use intensities to estimate annual heating and cooling loads. Energy-flow diagrams and equipment assumptions help us compare estimated input energy at equivalent loads."),
        ],
    },
]

def layout(title, description, content, prefix=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(description)}">
<title>{escape(title)}</title>
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="shell bar">
    <a class="brand" href="{prefix}index.html">Corban Oachs</a>
    <nav aria-label="Main navigation">
      <a href="{prefix}index.html#projects">Projects</a>
      <a href="{prefix}index.html#about">About</a>
      <a href="{prefix}index.html#credentials">Credentials</a>
      <a href="{prefix}index.html#contact">Contact</a>
      <a class="resume-link" href="{prefix}assets/corban-oachs-resume.pdf" download>Resume <span>PDF</span></a>
      <a href="{prefix}references.html">References</a>
    </nav>
  </div>
</header>
{content}
<footer class="shell footer"><span>Corban Oachs</span><span>UW–Stout Polytechnic · Class of 2029</span></footer>
</body>
</html>
"""

def cover_class(project):
    if "shop_photo" in project:
        return f' shop-photo shop-photo-{project["shop_photo"]}'
    return " drawing" if project.get("drawing") else ""

def flower_photo(image, caption, prefix, enlarge=False):
    photo_id = Path(image).stem
    frame = f'<span class="flower-frame {photo_id}"><img src="{prefix}assets/{image}" alt="{escape(caption)}" loading="lazy"></span>'
    if not enlarge:
        return frame
    return f"""<button class="flower-photo-button" type="button" popovertarget="{photo_id}" aria-label="Enlarge photo: {escape(caption)}">{frame}</button>
    <div class="flower-photo-preview" id="{photo_id}" role="dialog" aria-label="{escape(caption)}" popover>
      <button class="button secondary" type="button" popovertarget="{photo_id}" popovertargetaction="hide">Close</button>
      {frame}
    </div>"""

def project_card(project, featured=False):
    cover = ""
    if (featured or project.get("card_image") or "shop_photo" in project) and "image" in project:
        image, alt = project.get("card_photo", project["image"])
        modifier = cover_class(project)
        cover = f'<img class="card-image{modifier}" src="assets/{image}" alt="{escape(alt)}" loading="lazy">'
        if project.get("shop_photo") == "flower":
            cover = f'<div class="flower-card-image">{flower_photo(image, alt, "")}</div>'
    if featured and not cover and "steps" in project:
        items = "".join(f"<li>{step}</li>" for step in project["steps"])
        cover = f'<ol class="card-process" aria-label="Casting workflow">{items}</ol>'
    return f"""<article class="card">{cover}
  <div class="card-body">
    <p class="label">{project["category"]}</p>
    <h3><a href="projects/{project["slug"]}.html">{project["title"]}</a></h3>
    <p>{project["summary"]}</p>
  </div>
</article>"""

def file_link(project, prefix):
    filename, label = project["file"]
    extension = Path(filename).suffix[1:].upper()
    download = " download" if extension == "DOCX" else ""
    return f'<a class="button secondary" href="{prefix}assets/{filename}"{download}>{label} <span>{extension}</span></a>'

def project_page(project):
    cover = ""
    if "image" in project:
        image, alt = project["image"]
        modifier = cover_class(project)
        photo = f'<img src="../assets/{image}" alt="{escape(alt)}">'
        if project.get("shop_photo") == "flower":
            photo = flower_photo(image, alt, "../", enlarge=True)
        elif "shop_photo" in project:
            photo = f'<a href="../assets/{image}" aria-label="Open full-size image: {escape(alt)}">{photo}</a>'
        cover = f'<figure class="detail-cover{modifier}">{photo}<figcaption>{escape(alt)}</figcaption></figure>'
    sections = "".join(f'<section class="prose"><h2>{title}</h2><p>{body}</p></section>' for title, body in project.get("sections", []))
    gallery = ""
    if "gallery" in project:
        figures = []
        for name, caption in project["gallery"]:
            if project.get("shop_photo") == "flower":
                photo = flower_photo(name, caption, "../", enlarge=True)
            else:
                photo = f'<a href="../assets/{name}" aria-label="Open full-size image: {escape(caption)}"><img src="../assets/{name}" alt="{escape(caption)}" loading="lazy"></a>'
            figures.append(f'<figure>{photo}<figcaption>{escape(caption)}</figcaption></figure>')
        heading = project.get("gallery_title", "Prototype to expo")
        gallery_kind = project.get("gallery_kind")
        gallery_class = f"gallery-grid {gallery_kind}-gallery" if gallery_kind else "gallery-grid"
        gallery = f'<section class="gallery"><h2>{heading}</h2><div class="{gallery_class}">{"".join(figures)}</div></section>'
    motion = ""
    if "video" in project:
        filename, poster, description = project["video"]
        motion = f'<section class="prose motion"><h2>Motion study</h2><p>{description}</p><video controls playsinline preload="metadata" poster="../assets/{poster}" aria-label="FRED motion study"><source src="../assets/{filename}" type="video/mp4"></video><p><a href="../assets/{filename}" download>Download motion study (MP4)</a></p></section>'
    steps = ""
    if "steps" in project:
        items = "".join(f"<li>{step}</li>" for step in project["steps"])
        steps = f'<ol class="steps" aria-label="Casting workflow">{items}</ol>'
    status = '<p class="status">In progress</p>' if project.get("in_progress") else ""
    attachment = file_link(project, "../") if "file" in project else ""
    intro_class = "detail-intro with-cover" if cover else "detail-intro"
    content = f"""<main id="main" class="shell detail">
  <a class="back" href="../index.html#projects">All projects</a>
  <article>
    <div class="{intro_class}">
      <div><p class="label">{project["course"]}</p>
      <h1>{project["title"]}</h1>{status}
      <p class="lede">{project["summary"]}</p>{attachment}</div>
      {cover}
    </div>
    {steps}
    {sections}
{motion}
    {gallery}
  </article>
</main>"""
    return layout(project["title"] + " | Corban Oachs", project["summary"], content, "../")

def homepage():
    featured = "\n".join(project_card(p, featured=True) for p in PROJECTS[:3])
    remaining = "\n".join(project_card(p) for p in PROJECTS[3:])
    content = f"""<main id="main">
  <section class="hero">
    <div class="shell hero-layout">
      <div class="intro">
        <p class="label">Engineering portfolio</p>
        <h1>Corban <br>Oachs</h1>
        <p class="major">Mechanical Engineering<br>Manufacturing Engineering</p>
        <p class="school">University of Wisconsin–Stout Polytechnic<br>Class of 2029</p>
        <a class="button" href="#projects">Explore projects</a>
      </div>
      <figure class="hero-photo">
        <img src="assets/expo-prototype.webp" alt="Cutaway filtration prototype with exposed filter media and Arduino wiring">
        <figcaption>Air filtration prototype at the STEMM Expo</figcaption>
      </figure>
    </div>
  </section>
  <section class="shell projects" id="projects" aria-labelledby="projects-title">
    <h2 id="projects-title">Featured projects</h2>
    <div class="featured-grid">{featured}</div>
    <h2 class="more-title">More projects</h2>
    <div class="project-grid">{remaining}</div>
  </section>
  <section class="about-wrap">
    <div class="shell about" id="about" aria-labelledby="about-title">
      <div>
        <h2 id="about-title">About me</h2>
        <p>I study mechanical and manufacturing engineering at UW–Stout. I enjoy working through how a design becomes a finished part, from reading the drawing and setting up the machine to inspecting the result. I’m especially interested in automotive engineering, mechatronics, and vehicle dynamics.</p>
      </div>
      <dl>
        <div><dt>Manufacturing</dt><dd>Manual lathe and mill, sheet metal fabrication, 3D printing, silicone molding and epoxy casting</dd></div>
        <div><dt>Inspection</dt><dd>Digital calipers, micrometers, and height gauges</dd></div>
        <div><dt>CAD and visualization</dt><dd>SolidWorks and SolidWorks Visualize</dd></div>
      </dl>
    </div>
  </section>
  <section class="shell credentials" id="credentials" aria-labelledby="credentials-title">
    <h2 id="credentials-title">Credentials</h2>
    <dl class="credential-list">
      <div>
        <dt>SOLIDWORKS Design Associate (CSWA)</dt>
        <dd>Dassault Systèmes · May 8, 2026</dd>
        <dd><a href="assets/cswa-certificate.pdf" aria-label="View SOLIDWORKS Design Associate certificate (PDF)">View certificate (PDF)</a></dd>
      </div>
      <div>
        <dt>Learning Arduino: Foundations</dt>
        <dd>LinkedIn Learning course completion · October 2, 2025</dd>
        <dd><a href="assets/learning-arduino-foundations-certificate.pdf" aria-label="View Learning Arduino: Foundations certificate (PDF)">View certificate (PDF)</a></dd>
      </div>
    </dl>
  </section>
  <section class="contact-wrap" id="contact" aria-labelledby="contact-title">
    <div class="shell contact">
      <div>
        <h2 id="contact-title">Contact</h2>
        <p>I’m seeking summer 2027 internships in mechanical or manufacturing engineering, with interest in manufacturing technician roles or operator internships.</p>
      </div>
      <ul class="contact-links">
        <li><a href="mailto:corbanoachs211@gmail.com">corbanoachs211@gmail.com</a></li>
        <li><a href="https://www.linkedin.com/in/corbanoachs">LinkedIn</a></li>
      </ul>
    </div>
  </section>
</main>"""
    return layout("Corban Oachs | Engineering Portfolio", "Mechanical and manufacturing engineering projects by Corban Oachs at UW–Stout Polytechnic.", content)

def references_page():
    references = [
        ("Allison Jennings", "General Manager, Wow! Zone Family Entertainment Center", "Former manager, 2022–2026", "507-381-4142"),
        ("Allison Twite", "Food and Beverage Manager, Wow! Zone Family Entertainment Center", "Former manager, 2024–2026", "507-625-2695"),
        ("Josh Livingston", "Event and League Manager, Wow! Zone Family Entertainment Center", "Former manager, 2024–2026", "507-475-3361"),
        ("Kurt Balbach", "Operator, Champions Pro Shop (Mankato)", "Former coach, 2021–2025", "507-317-1551"),
    ]
    entries = "\n".join(f"""<article class="reference">
      <h2>{name}</h2>
      <p>{role}<br>{relationship}</p>
      <a href="tel:+1{phone.replace('-', '')}">{phone}</a>
    </article>""" for name, role, relationship, phone in references)
    content = f"""<main id="main" class="shell detail">
  <a class="back" href="index.html">Portfolio home</a>
  <h1>Professional references</h1>
  <div class="reference-list">{entries}</div>
</main>"""
    return layout("Professional References | Corban Oachs", "Professional references for Corban Oachs.", content)

if __name__ == "__main__":
    (DIST / "projects").mkdir(exist_ok=True)
    (DIST / "index.html").write_text(homepage(), encoding="utf-8")
    (DIST / "references.html").write_text(references_page(), encoding="utf-8")
    for project in PROJECTS:
        (DIST / "projects" / (project["slug"] + ".html")).write_text(project_page(project), encoding="utf-8")
