// Runs game.py in the browser with Pyodide (Python for web pages),
// and gives it a picture to draw on and a terminal to talk through.

const PYTHON = "https://cdn.jsdelivr.net/npm/pyodide@314.0.8/";
const ctx = document.getElementById("screen").getContext("2d");
const log = document.getElementById("log");
const choices = document.getElementById("choices");
const form = document.getElementById("form");
const box = document.getElementById("answer");

// What Quick start answers for you, up to the first city.
const QUICK_START = [
  "N", "N", "1", "1", "2",                       // no extra story, lumberjack, The Rockies, December
  "Alex", "Sam", "Jo", "Max", "Lee", "Y",        // names
  "300", "Y", "10", "Y", "50", "Y", "3", "Y", "30", "Y",   // supplies
];
let autoAnswers = [];

// ---------- Terminal ----------
let recent = [];   // lines printed since the last answer
let lastFound = []; // kept so the buttons stay after a mistyped answer

function write(text, isAnswer) {
  const el = document.createElement(isAnswer ? "b" : "span");
  el.textContent = text;
  log.append(el);
  while (log.childNodes.length > 600) log.firstChild.remove();
  log.scrollTop = log.scrollHeight;
}

function printLine(text) {
  recent.push(...text.split("\n"));
  write(text + "\n");
}

function showButtons(list) {   // list of [label, what it does]
  choices.replaceChildren(...list.map(([label, action]) => {
    const button = document.createElement("button");
    button.textContent = label;
    button.onclick = action;
    return button;
  }));
  log.scrollTop = log.scrollHeight;
}

// Turn "1. Edmonton" lines and (Y/N) questions into buttons.
function findChoices(prompt) {
  if (/\(Y\/N\)/.test(prompt)) return [["Yes", "Y"], ["No", "N"]];
  if (!/choice|number of your answer|^\s*:\s*$/.test(prompt)) return [];
  // Only look at the newest list, which starts at its "1." line.
  const from = recent.findLastIndex((line) => /^\s*1\. /.test(line));
  const found = recent.slice(Math.max(from, 0)).map((line) => line.match(/^\s*(\d)\. (.+)/)).filter(Boolean).map((m) => [m[2].trim(), m[1]]);
  if (found.length) lastFound = found;
  return lastFound;
}

function ask(prompt) {
  write(prompt);
  const yesNo = /\(Y\/N\)/.test(prompt);
  if (autoAnswers.length) {
    const answer = autoAnswers.shift();
    write(answer + "\n", true);
    if (!yesNo) recent = [];
    return Promise.resolve(answer);
  }
  return new Promise((resolve) => {
    const send = (answer) => {
      form.onsubmit = (e) => e.preventDefault();
      box.disabled = form.lastElementChild.disabled = true;
      box.value = "";
      choices.replaceChildren();
      write(answer + "\n", true);
      if (!yesNo) recent = [];   // a list can come before a Yes/No question
      resolve(answer);
    };
    showButtons(findChoices(prompt).map(([label, answer]) => [label, () => send(answer)]));
    box.disabled = form.lastElementChild.disabled = false;
    // Don't pop up the keyboard on phones.
    if (matchMedia("(hover: hover)").matches) box.focus({ preventScroll: true });
    form.onsubmit = (e) => { e.preventDefault(); send(box.value); };
  });
}

// ---------- Picture ----------
const sprites = {};
const files = ["background_sprite", "road_sprite", "wagon_sprite"];
for (let n = 0; n <= 15; n++) files.push("building_sprite_" + n);

const loadSprite = (name) => new Promise((done, fail) => {
  const img = new Image();
  img.onload = () => { sprites[`sprites/${name}.png`] = img; done(); };
  img.onerror = () => fail(new Error("Could not load " + name));
  img.src = `sprites/${name}.png`;
});

function label(color, y, background, padding, text, x, size) {
  ctx.font = `${size}px "Pixelated Elegance"`;
  const m = ctx.measureText(text);
  const w = m.width, h = m.fontBoundingBoxAscent + m.fontBoundingBoxDescent;
  ctx.fillStyle = background;
  ctx.fillRect(x - w / 2 - padding, y - h / 2 - padding, w + padding * 2, h + padding * 2);
  ctx.fillStyle = color;
  ctx.textAlign = "left";
  ctx.fillText(text, x - w / 2, y - h / 2 + m.fontBoundingBoxAscent);
}

const screenModule = {
  ask, label,
  clear(color) { ctx.fillStyle = color; ctx.fillRect(0, 0, 640, 480); },
  line(x1, y1, x2, y2, color, width) {
    ctx.strokeStyle = color; ctx.lineWidth = width;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  },
  rect(x, y, w, h, color, width) {
    // a very thick outline is the same as a filled box
    if (width * 2 >= Math.min(w, h)) { ctx.fillStyle = color; ctx.fillRect(x, y, w, h); }
    else { ctx.strokeStyle = color; ctx.lineWidth = width; ctx.strokeRect(x + width / 2, y + width / 2, w - width, h - width); }
  },
  title(color, y, text) {
    ctx.font = "bold 41px Arial, sans-serif"; ctx.textAlign = "center"; ctx.fillStyle = color;
    ctx.fillText(text, 320, y + 33);
  },
  image(name, x, y) { ctx.drawImage(sprites[name], x, y); },
  hold: (ms) => new Promise((done) => setTimeout(done, autoAnswers.length ? 900 : ms)),
};

// ---------- Start ----------
const again = [["Play again", () => location.reload()]];

async function start() {
  const picked = new Promise((resolve) => {
    write("Canada Crossing\n\nLead five tourists on a winter road trip across Canada. Pick a route, keep your supplies up and reach the far side of the country with at least one of them alive.\n\n");
    showButtons([
      ["Quick start", () => { autoAnswers = [...QUICK_START]; resolve(); }],
      ["Full setup", () => resolve()],
    ]);
  });

  const read = async (name) => {
    const reply = await fetch(name);
    if (!reply.ok) throw new Error("Could not load " + name);
    return reply.text();
  };
  const getReady = (async () => {
    await Promise.all([...files.map(loadSprite), document.fonts.load('16px "Pixelated Elegance"')]);
    screenModule.image("sprites/background_sprite.png", 0, 0);
    screenModule.image("sprites/building_sprite_9.png", 60, 50);
    screenModule.image("sprites/building_sprite_10.png", 420, 0);
    screenModule.image("sprites/building_sprite_4.png", 0, 150);
    screenModule.image("sprites/building_sprite_4.png", 300, 150);
    screenModule.image("sprites/building_sprite_4.png", 600, 150);
    for (const x of [0, 335]) screenModule.image("sprites/road_sprite.png", x, 300);
    screenModule.image("sprites/wagon_sprite.png", 300, 255);

    const python = await loadPyodide({ indexURL: PYTHON });
    python.setStdout({ batched: printLine });
    python.registerJsModule("screen", screenModule);
    for (const name of ["web_library.py", "quiz_questions.txt", "dictionary_text.txt"])
      python.FS.writeFile(name, await read(name));
    return [python, await read("game.py")];
  })();
  getReady.catch(() => {});

  await picked;
  showButtons([]);
  write("Loading Python. This can take a few seconds the first time.\n");
  const [python, game] = await getReady;
  await python.runPythonAsync(game);
  write("\nThanks for playing!\n");
  showButtons(again);
}

start().catch((error) => {
  console.error(error);
  write("\nThe game stopped because something went wrong. Check your connection, then press Play again.\n");
  showButtons(again);
});
