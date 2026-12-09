// Arma el PDF de las 12 láminas y el zip de entrega de Skarlett.
// Se corre con Node porque en este equipo no hay Python instalado.
// No sube nada y no toca git.

import { createServer } from "node:http";
import { spawn } from "node:child_process";
import { mkdir, readFile, writeFile, rm } from "node:fs/promises";
import { createReadStream } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { PDFDocument } from "pdf-lib";
import JSZip from "jszip";

const here = path.dirname(fileURLToPath(import.meta.url));
const repo = path.resolve(here, "../../..");
const present = path.join(repo, "evaluaciones", "ET", "presentacion");
const exportDir = path.join(present, "export");
const entregaDir = path.join(repo, "evaluaciones", "ET", "entrega");
const zipName = "SkarlettTropan-001V-A.zip";
const pdfName = "Kiran-examen-transversal.pdf";
const chrome = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const port = 4179;
const slides = 12;

const mime = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css",
  ".js": "text/javascript",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".woff2": "font/woff2",
  ".pdf": "application/pdf",
};

function startServer() {
  const server = createServer((req, res) => {
    const url = new URL(req.url, `http://127.0.0.1:${port}`);
    const rel = decodeURIComponent(url.pathname).replace(/^\/+/, "");
    const file = path.join(repo, rel);
    if (!file.startsWith(repo)) {
      res.writeHead(403);
      res.end();
      return;
    }
    const stream = createReadStream(file);
    stream.on("error", () => {
      res.writeHead(404);
      res.end();
    });
    stream.on("open", () => {
      res.writeHead(200, { "Content-Type": mime[path.extname(file).toLowerCase()] || "application/octet-stream" });
    });
    stream.pipe(res);
  });
  return new Promise((resolve) => server.listen(port, "127.0.0.1", () => resolve(server)));
}

function shot(index, dest) {
  const url = `http://127.0.0.1:${port}/evaluaciones/ET/presentacion/index.html?slide=${index}`;
  const args = [
    "--headless=new",
    "--disable-gpu",
    "--hide-scrollbars",
    "--force-device-scale-factor=1",
    "--window-size=1920,1080",
    "--virtual-time-budget=12000",
    "--run-all-compositor-stages-before-draw",
    `--screenshot=${dest}`,
    url,
  ];
  return new Promise((resolve, reject) => {
    const child = spawn(chrome, args, { stdio: "ignore" });
    child.on("error", reject);
    child.on("exit", (code) => (code === 0 ? resolve() : reject(new Error(`Chrome salió con código ${code} en la lámina ${index}`))));
  });
}

async function makePdf(pngs) {
  const pdf = await PDFDocument.create();
  for (const png of pngs) {
    const bytes = await readFile(png);
    const image = await pdf.embedPng(bytes);
    const page = pdf.addPage([960, 540]);
    page.drawImage(image, { x: 0, y: 0, width: 960, height: 540 });
  }
  const out = path.join(exportDir, pdfName);
  await writeFile(out, await pdf.save());
  return out;
}

async function referencedFiles() {
  const html = await readFile(path.join(present, "index.html"), "utf8");
  const found = new Set();
  const re = /(?:src|href|data-zoom-src)=["'](\.\.\/[^"']+)["']|url\(\s*['"]?(\.\.\/[^"')]+)['"]?\s*\)/g;
  let match;
  while ((match = re.exec(html))) {
    const raw = match[1] || match[2];
    found.add(path.normalize(path.join(present, raw)));
  }
  return [...found];
}

async function makeZip(pdfPath) {
  const zip = new JSZip();
  const root = zip.folder("SkarlettTropan-001V-A");
  const add = async (abs, inside) => {
    root.file(inside.replaceAll("\\", "/"), await readFile(abs));
  };

  await add(path.join(repo, "evaluaciones", "ET", "integrantes.html"), "Integrantes-Equipo-Kiran.html");
  await add(path.join(repo, "evaluaciones", "ET", "skarlett", "guia-defensa-b1-b6.md"), "Guia-defensa-Skarlett-Tropan.md");
  await add(pdfPath, pdfName);
  await add(path.join(present, "index.html"), "evaluaciones/ET/presentacion/index.html");

  for (const file of await referencedFiles()) {
    const inside = path.relative(repo, file);
    await add(file, inside);
  }

  root.file(
    "LEEME.txt",
    [
      "Equipo Kiran · Examen transversal · GPY1102",
      "",
      "Integrantes-Equipo-Kiran.html  nombres del equipo",
      "Kiran-examen-transversal.pdf   las 12 láminas, una por página",
      "evaluaciones/ET/presentacion/index.html   la misma presentación, con flechas",
      "Guia-defensa-Skarlett-Tropan.md   ensayo oral de Skarlett, no se lee en la defensa",
      "",
      "Para abrir el HTML hay que descomprimir la carpeta completa.",
      "Flechas cambian de lámina. F pone pantalla completa. N abre las notas.",
      "",
    ].join("\r\n"),
  );

  const out = path.join(entregaDir, zipName);
  await mkdir(entregaDir, { recursive: true });
  await writeFile(out, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  return out;
}

const server = await startServer();
await mkdir(exportDir, { recursive: true });
const shotsDir = path.join(exportDir, "_laminas");
await rm(shotsDir, { recursive: true, force: true });
await mkdir(shotsDir, { recursive: true });

const pngs = [];
for (let i = 1; i <= slides; i += 1) {
  const dest = path.join(shotsDir, `lamina-${String(i).padStart(2, "0")}.png`);
  process.stdout.write(`Lámina ${i}\n`);
  await shot(i, dest);
  pngs.push(dest);
}

const pdfPath = await makePdf(pngs);
const zipPath = await makeZip(pdfPath);
server.close();
await rm(shotsDir, { recursive: true, force: true });

const pdfStat = (await readFile(pdfPath)).length;
const zipStat = (await readFile(zipPath)).length;
process.stdout.write(`PDF ${pdfPath} ${pdfStat}\nZIP ${zipPath} ${zipStat}\n`);
