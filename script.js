// Builds the page from content.js.

const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

// Small helper: make an element with some text and a class.
function make(tag, text, className) {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (className) el.className = className;
  return el;
}

function makeLink(text, url) {
  const a = make("a", text);
  a.href = url;
  return a;
}

// ---------- Header ----------
document.title = me.name;
document.getElementById("intro").textContent = me.intro;

// Put every letter of the name in its own span so each one can squish.
const nameEl = document.getElementById("name");
nameEl.setAttribute("aria-label", me.name);
let count = 0;
for (const word of me.name.split(" ")) {
  const wordEl = make("span", "", "word");
  wordEl.setAttribute("aria-hidden", "true");
  for (const letter of word) {
    const letterEl = make("span", letter, "letter");
    letterEl.style.setProperty("--i", count++);
    wordEl.append(letterEl);
  }
  nameEl.append(wordEl);
}

// ---------- Contact ----------
const links = document.getElementById("links");
if (me.email) links.append(makeLink(me.email, "mailto:" + me.email));
if (me.github) links.append(makeLink("GitHub", me.github));
if (me.linkedin) links.append(makeLink("LinkedIn", me.linkedin));
if (me.resume) links.append(makeLink("Resume", me.resume));

// ---------- Foam edges ----------
for (const foam of document.querySelectorAll(".foam")) {
  for (let n = 0; n <= 20; n++) {
    const circle = make("i");
    circle.style.left = n * 5 + "%";
    circle.style.width = 8 + (n * 7) % 5 * 1.5 + "%";
    circle.style.animationDelay = -(n * 1.7) % 10 + "s";
    foam.append(circle);
  }
}

// ---------- Projects ----------
function showPreview(stage, controls, project) {
  stage.replaceChildren();
  stage.classList.remove("running");
  controls.replaceChildren();

  if (project.preview) {
    const isVideo = project.preview.endsWith(".mp4");
    const media = make(isVideo ? "video" : "img");
    media.src = project.preview;
    if (isVideo) media.controls = true;
    else media.alt = "Screenshot of " + project.title;
    stage.append(media);
  }

  if (project.run) {
    const button = make("button", "Run", "run");
    button.setAttribute("aria-label", "Run " + project.title);
    button.onclick = () => runProject(stage, controls, project);
    stage.append(button);
  }
}

function runProject(stage, controls, project) {
  const frame = make("iframe");
  frame.src = project.run;
  frame.title = project.title;
  frame.allow = "fullscreen";
  frame.onload = () => frame.focus();   // so keyboard controls work right away
  stage.append(frame);
  stage.classList.add("running");
  stage.querySelector(".run").disabled = true;

  const stop = make("button", "Stop");
  stop.onclick = () => {
    stop.disabled = true;
    frame.classList.add("closing");      // shrink back into the Run bubble
    setTimeout(() => {
      showPreview(stage, controls, project);
      stage.querySelector(".run").focus({ preventScroll: true });
    }, calm ? 0 : 400);
  };
  controls.append(stop);

  if (document.fullscreenEnabled) {
    const full = make("button", "Full screen");
    full.onclick = () => frame.requestFullscreen().catch(() => full.remove());
    controls.append(full);
  }
}

for (const project of projects) {
  const article = make("article");

  const info = make("div", "", "info");
  info.append(make("h3", project.title));
  if (project.finished) info.append(make("p", "Finished " + project.finished, "finished"));
  if (project.madeFor) info.append(make("p", "Made for " + project.madeFor, "made-for"));
  info.append(make("p", project.about));
  if (project.highlights && project.highlights.length) {
    const list = make("ul", "", "highlights");
    for (const point of project.highlights) list.append(make("li", point));
    info.append(list);
  }
  const tools = make("ul", "", "made-with");
  for (const tool of project.madeWith || []) tools.append(make("li", tool));
  info.append(tools);
  if (project.code) info.append(makeLink("View the code", project.code));
  article.append(info);

  if (project.run || project.preview) {
    const stage = make("div", "", "stage");
    const controls = make("div", "", "controls");
    const right = make("div");
    right.append(stage);
    if (project.caption) right.append(make("p", project.caption, "caption"));
    right.append(controls);
    showPreview(stage, controls, project);
    article.append(right);
  }

  document.getElementById("project-list").append(article);
}
