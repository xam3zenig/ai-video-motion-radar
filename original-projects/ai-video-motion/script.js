const canvas = document.getElementById('motionCanvas');
const ctx = canvas.getContext('2d');
const styleLabel = document.getElementById('styleLabel');

let width, height;
let particles = [];
let styleIndex = 0;
const styles = ['particles', 'waves', 'noise', 'orbits', 'grid'];

function resize() {
  width = canvas.parentElement.clientWidth;
  height = 400;
  canvas.width = width;
  canvas.height = height;
}
window.addEventListener('resize', resize);
resize();

class Particle {
  constructor() { this.reset(); }
  reset() {
    this.x = Math.random() * width;
    this.y = Math.random() * height;
    this.vx = (Math.random() - 0.5) * 2;
    this.vy = (Math.random() - 0.5) * 2;
    this.size = Math.random() * 3 + 1;
    this.hue = Math.random() * 60 + 180;
  }
  update() {
    this.x += this.vx;
    this.y += this.vy;
    if (this.x < 0 || this.x > width) this.vx *= -1;
    if (this.y < 0 || this.y > height) this.vy *= -1;
  }
  draw() {
    ctx.fillStyle = `hsla(${this.hue}, 70%, 60%, 0.8)`;
    ctx.beginPath();
    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
    ctx.fill();
  }
}

for (let i = 0; i < 60; i++) particles.push(new Particle());

function drawParticles() {
  ctx.fillStyle = 'rgba(11, 12, 16, 0.25)';
  ctx.fillRect(0, 0, width, height);
  particles.forEach(p => { p.update(); p.draw(); });
}

function drawWaves(t) {
  ctx.fillStyle = 'rgba(11, 12, 16, 0.3)';
  ctx.fillRect(0, 0, width, height);
  ctx.strokeStyle = '#66fcf1';
  ctx.lineWidth = 2;
  ctx.beginPath();
  for (let x = 0; x <= width; x += 10) {
    const y = height / 2 + Math.sin(x * 0.01 + t * 0.005) * 40;
    if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
  }
  ctx.stroke();
}

function drawNoise(t) {
  ctx.fillStyle = 'rgba(11, 12, 16, 0.4)';
  ctx.fillRect(0, 0, width, height);
  for (let i = 0; i < 200; i++) {
    const x = Math.random() * width;
    const y = Math.random() * height;
    const hue = 180 + (Math.sin(t * 0.001 + i) * 60);
    ctx.fillStyle = `hsla(${hue}, 70%, 50%, 0.3)`;
    ctx.fillRect(x, y, 2, 2);
  }
}

function drawOrbits(t) {
  ctx.fillStyle = 'rgba(11, 12, 16, 0.3)';
  ctx.fillRect(0, 0, width, height);
  const cx = width / 2, cy = height / 2;
  ctx.strokeStyle = '#66fcf1';
  ctx.lineWidth = 1.5;
  for (let r = 30; r < 150; r += 20) {
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.stroke();
  }
  const p1 = { x: cx + Math.cos(t * 0.002) * 100, y: cy + Math.sin(t * 0.002) * 100 };
  const p2 = { x: cx + Math.cos(t * 0.002 + Math.PI) * 100, y: cy + Math.sin(t * 0.002 + Math.PI) * 100 };
  ctx.fillStyle = '#66fcf1';
  ctx.beginPath(); ctx.arc(p1.x, p1.y, 4, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(p2.x, p2.y, 4, 0, Math.PI * 2); ctx.fill();
}

function drawGrid(t) {
  ctx.fillStyle = 'rgba(11, 12, 16, 0.4)';
  ctx.fillRect(0, 0, width, height);
  ctx.strokeStyle = '#45a29e';
  ctx.lineWidth = 1;
  const offset = (t * 0.5) % 40;
  for (let x = offset; x < width; x += 40) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, height); ctx.stroke();
  }
  for (let y = offset; y < height; y += 40) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(width, y); ctx.stroke();
  }
}

const drawers = [drawParticles, drawWaves, drawNoise, drawOrbits, drawGrid];
let t = 0;

function animate() {
  const drawer = drawers[styleIndex];
  drawer(t);
  t += 1;
  requestAnimationFrame(animate);
}
animate();

document.getElementById('btnReset').addEventListener('click', () => {
  particles.forEach(p => p.reset());
});
document.getElementById('btnStyle').addEventListener('click', () => {
  styleIndex = (styleIndex + 1) % styles.length;
  styleLabel.textContent = `Style: ${styles[styleIndex]}`;
});
