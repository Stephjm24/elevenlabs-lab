const projects = document.getElementById("projects");

function textElement(tag, text, className) {
  const element = document.createElement(tag);
  element.textContent = text;
  if (className) element.className = className;
  return element;
}

function projectEntry(project) {
  const entry = document.createElement("details");
  entry.className = "entry";
  if (project.id) entry.id = project.id;

  const summary = document.createElement("summary");
  summary.append(
    textElement("span", project.title, "entry-title"),
    textElement("span", project.pushes || "", "kind"),
    textElement("span", project.status || "Published", "state")
  );

  const body = document.createElement("div");
  body.className = "entry-note";
  if (project.hook) body.append(textElement("p", project.hook));
  if (project.observation) body.append(textElement("p", project.observation));
  if (project.audio) {
    const sample = document.createElement("figure");
    const audio = document.createElement("audio");
    audio.controls = true;
    audio.preload = "none";
    audio.src = project.audio;
    audio.setAttribute("aria-label", "Audio sample for " + project.title);
    sample.append(audio);
    if (project.caption) sample.append(textElement("figcaption", project.caption));
    body.append(sample);
  } else if (project.caption) {
    body.append(textElement("p", project.caption));
  }
  for (const [url, label] of [[project.link, "Open experiment"], [project.notes, "Read the lab notes"]]) {
    if (url) {
      const link = textElement("a", label, "entry-link");
      link.href = url;
      body.append(link);
    }
  }
  entry.append(summary, body);
  return entry;
}

function openLinkedEntry() {
  const target = document.getElementById(location.hash.slice(1));
  if (target instanceof HTMLDetailsElement && projects.contains(target)) {
    target.open = true;
    target.scrollIntoView();
  }
}

async function loadGallery() {
  try {
    const response = await fetch("projects.json");
    if (!response.ok) throw new Error("Index unavailable");
    const list = await response.json();
    if (!Array.isArray(list)) throw new Error("Invalid index");
    if (list.length) {
      projects.replaceChildren(...list.map(projectEntry));
      openLinkedEntry();
    } else {
      projects.replaceChildren(textElement("p", "No entries in the notebook yet.", "status"));
    }
  } catch {
    projects.querySelector(".status").prepend("The project index couldn’t load. ");
  }
}

window.addEventListener("hashchange", openLinkedEntry);
loadGallery();
