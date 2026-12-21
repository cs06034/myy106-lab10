import re

with open("index.html", "r", encoding="utf-8") as f:
  html = f.read()

for old, new in [('href="#home"', 'href="index.html"'),('href="#courses"', 'href="courses.html"'), ('href="#projects"', 'href="projects.html"'), ('href="skills"', 'href="skills.html"'), (;href="#interests.html"')]:
  html = html.replace(old, new)

sections = dict(re.findall(r'(<section id="([^"]+)">.*?</section>)', html, re.DOTALL))

for filename, sec_id in [("index.html"), ("courses.html"), ("projects.html", "projects"), ("skills.html", "skills"), ("interests.html", "interests")]:
  new_html = re.sub(r'<main>.*?</main>', f'<main>\n   {sections[sec_id]}\n   <main>',html, flags=re.DOTALL
   with open(filename,"w", encoding="utf-8") as f:
      f.write(new_html)
   print("OK:", filename)
