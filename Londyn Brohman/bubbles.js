// The floating bubbles in the header. They drift, bump into each other,
// steer around the text, move away from the mouse, and pop when clicked.

const header = document.getElementById("top");
const canvas = document.getElementById("bubbles");
const ctx = canvas.getContext("2d");
const score = document.getElementById("score");
const RIMS = ["#ffbf91", "#a9d0f5", "#fffaf5"];

let width, height, bubbles = [], bits = [], walls = [];
let popped = 0, visible = true, last = 0;
const mouse = { x: -999, y: -999 };

const random = (min, max) => min + Math.random() * (max - min);

// Draw each bubble once to its own small canvas, then reuse that picture.
function paintBubble(r, text, rim) {
  const scale = Math.min(devicePixelRatio || 1, 2);
  const pic = document.createElement("canvas");
  pic.width = pic.height = (r * 2 + 4) * scale;
  const p = pic.getContext("2d");
  p.scale(scale, scale);
  p.translate(r + 2, r + 2);

  const film = p.createRadialGradient(-r * 0.25, -r * 0.3, r * 0.2, 0, 0, r);
  film.addColorStop(0, "rgba(255,255,255,0.04)");
  film.addColorStop(0.7, rim + "30");
  film.addColorStop(1, rim + "c0");
  p.fillStyle = film;
  p.beginPath(); p.arc(0, 0, r, 0, 7); p.fill();
  p.strokeStyle = rim; p.lineWidth = 2; p.stroke();

  // Shine
  p.lineCap = "round"; p.strokeStyle = "#fff"; p.lineWidth = r * 0.1;
  p.beginPath(); p.arc(0, 0, r * 0.76, 3.5, 4.4); p.stroke();
  p.beginPath(); p.arc(0, 0, r * 0.76, 4.72, 4.76); p.stroke();

  p.fillStyle = "#fff"; p.textAlign = "center"; p.textBaseline = "middle";
  // Shrink wide words so they fit inside the shine.
  p.font = `600 ${r * 0.62}px Unbounded, sans-serif`;
  const fit = Math.min(1, r * 1.32 / p.measureText(text).width);
  p.font = `600 ${r * 0.62 * fit}px Unbounded, sans-serif`;
  p.fillText(text, 0, r * 0.08);
  return pic;
}

function addBubble(index, y) {
  const biggest = Math.max(42, Math.min(width * 0.085, 92));
  const r = biggest * [1, 0.62, 0.8, 0.5][index % 4];
  const text = me.bubbles[index];
  bubbles.push({
    index, r, x: random(r, width - r), y,
    vx: random(-20, 20), vy: random(-30, -10), wobble: random(0, 6), squish: 0,
    pic: paintBubble(r, text, RIMS[index % 3]),
  });
}

function setup() {
  const box = header.getBoundingClientRect();
  if (box.width === width && box.height === height) return;
  width = box.width; height = box.height;
  const scale = Math.min(devicePixelRatio || 1, 2);
  canvas.width = width * scale; canvas.height = height * scale;
  ctx.setTransform(scale, 0, 0, scale, 0, 0);

  // The text blocks that bubbles steer around
  walls = [...header.querySelectorAll(".word, #intro, .pill")].map((el) => {
    const b = el.getBoundingClientRect();
    return { x1: b.left - box.left, y1: b.top - box.top, x2: b.right - box.left, y2: b.bottom - box.top };
  });

  // Close the gaps between them so no bubble gets stuck in the middle.
  for (let i = 0; i < walls.length - 1; i++) walls[i].y2 = walls[i + 1].y1;

  bubbles = []; bits = [];
  const total = Math.min(me.bubbles.length, width < 600 ? 9 : 12);
  for (let i = 0; i < total; i++) addBubble(i, random(height * 0.3, height - 60));
  for (let i = 0; i < 240; i++) move(1 / 60);   // settle before the first frame
  draw();
}

function push(b, dx, dy, amount) {
  const d = Math.hypot(dx, dy) || 1;
  b.vx += dx / d * amount; b.vy += dy / d * amount;
}

function move(dt) {
  for (const b of bubbles) {
    b.wobble += dt;
    b.squish *= 0.93;
    b.vx += Math.sin(b.wobble * 0.9 + b.index) * 9 * dt;
    b.vy += Math.cos(b.wobble * 0.7 + b.index) * 9 * dt;

    // Text
    for (const w of walls) {
      const nx = Math.max(w.x1, Math.min(b.x, w.x2)), ny = Math.max(w.y1, Math.min(b.y, w.y2));
      let dx = b.x - nx, dy = b.y - ny;
      if (!dx && !dy) { dx = 1; dy = 0.7; }        // inside the text: head right and down
      const gap = b.r + 8 - Math.hypot(b.x - nx, b.y - ny);
      if (gap > 0) push(b, dx, dy, Math.min(gap, 60) * 14 * dt);
    }
    // Mouse
    const mx = b.x - mouse.x, my = b.y - mouse.y, md = Math.hypot(mx, my);
    if (md > b.r && md < b.r + 70) push(b, mx, my, 420 * dt);

    // Edges (the bottom stops above the foam)
    const floor = height - 70;
    if (b.x < b.r) b.vx += (b.r - b.x) * 16 * dt;
    if (b.x > width - b.r) b.vx -= (b.x - width + b.r) * 16 * dt;
    if (b.y < b.r) b.vy += (b.r - b.y) * 16 * dt;
    if (b.y > floor - b.r) b.vy -= Math.min(b.y - floor + b.r, 90) * 16 * dt;
  }

  // Bubbles bumping into each other
  for (let i = 0; i < bubbles.length; i++) for (let j = i + 1; j < bubbles.length; j++) {
    const a = bubbles[i], b = bubbles[j];
    const dx = b.x - a.x, dy = b.y - a.y, gap = a.r + b.r - Math.hypot(dx, dy);
    if (gap > 0) {
      push(b, dx, dy, gap * 12 * dt); push(a, dx, dy, -gap * 12 * dt);
      if (gap > 3) a.squish = b.squish = Math.min(0.1, Math.max(a.squish, gap * 0.006));
    }
  }

  for (const b of bubbles) {
    b.vx *= 0.988; b.vy *= 0.988;
    b.x += b.vx * dt; b.y += b.vy * dt;
  }
  for (const bit of bits) {
    bit.vy += 620 * dt; bit.life -= dt;
    bit.x += bit.vx * dt; bit.y += bit.vy * dt;
  }
  bits = bits.filter((bit) => bit.life > 0);
}

function draw() {
  ctx.clearRect(0, 0, width, height);
  for (const b of bubbles) {
    const s = Math.sin(b.wobble * 2.4) * 0.018 + Math.sin(b.wobble * 16) * b.squish;
    const size = b.r * 2 + 4;
    ctx.drawImage(b.pic, b.x - size / 2 * (1 + s), b.y - size / 2 * (1 - s), size * (1 + s), size * (1 - s));
  }
  ctx.textAlign = "center";
  for (const bit of bits) {
    ctx.globalAlpha = Math.min(1, bit.life * 2.5);
    ctx.fillStyle = bit.color;
    ctx.font = `700 ${bit.size}px Unbounded, sans-serif`;
    ctx.fillText(bit.text, bit.x, bit.y);
  }
  ctx.globalAlpha = 1;
}

// A popped bubble bursts into 0s and 1s.
function pop(b) {
  bubbles.splice(bubbles.indexOf(b), 1);
  for (let i = 0; i < 16 && !calm; i++) {
    const angle = i / 16 * Math.PI * 2, speed = random(90, 300);
    bits.push({
      x: b.x + Math.cos(angle) * b.r * 0.7, y: b.y + Math.sin(angle) * b.r * 0.7,
      vx: Math.cos(angle) * speed, vy: Math.sin(angle) * speed - 120,
      text: Math.random() < 0.5 ? "0" : "1", size: random(12, 24),
      color: RIMS[i % 3], life: random(0.6, 1.1),
    });
  }
  for (const other of bubbles) {
    const dx = other.x - b.x, dy = other.y - b.y;
    if (Math.hypot(dx, dy) < b.r + 190) push(other, dx, dy, 110);
  }
  popped++;
  score.textContent = popped + " popped";
  score.classList.remove("bump"); void score.offsetWidth; score.classList.add("bump");
  if (calm) draw();
  // A new one floats up from the foam.
  setTimeout(() => { addBubble(b.index, calm ? b.y : height + b.r); if (calm) draw(); }, 1400);
}

const place = (e) => {
  const box = canvas.getBoundingClientRect();
  return { x: e.clientX - box.left, y: e.clientY - box.top };
};
header.addEventListener("pointermove", (e) => { if (e.pointerType === "mouse") Object.assign(mouse, place(e)); });
header.addEventListener("pointerleave", () => { mouse.x = mouse.y = -999; });
canvas.addEventListener("click", (e) => {
  const at = place(e);
  const hit = bubbles.findLast((b) => Math.hypot(b.x - at.x, b.y - at.y) < b.r + 6);
  if (hit) pop(hit);
});

function loop(now) {
  const dt = Math.min((now - last) / 1000, 1 / 30);
  last = now;
  if (visible) { move(dt); draw(); }
  requestAnimationFrame(loop);
}

// Wait for the lettering to load so the bubbles use the right font.
Promise.race([
  Promise.all([document.fonts.load("600 20px Unbounded"), document.fonts.load("400 20px Figtree")]),
  new Promise((done) => setTimeout(done, 1500)),
]).catch(() => {}).then(() => {
  setup();
  new ResizeObserver(setup).observe(header);
  new IntersectionObserver((seen) => { visible = seen[0].isIntersecting; }).observe(header);
  if (!calm) requestAnimationFrame(loop);
});
