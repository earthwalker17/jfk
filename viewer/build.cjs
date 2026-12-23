// Build two self-contained files. Opening either one makes no network requests.
const fs = require("node:fs");
const path = require("node:path");
const { gzipSync } = require("node:zlib");
const esbuild = require("esbuild");
const dictionary = require("./en.json");
const read = name => fs.readFileSync(path.resolve(__dirname, name));
const out = path.resolve(__dirname, "../dist");
fs.mkdirSync(out, { recursive: true });

const model = gzipSync(read("../models/Dealey-1963.glb"), { level: 9 }).toString("base64");
const poster = read("../docs/figures/overview.png").toString("base64");
const checks = read("../data/validation/checks.json").toString();
const license = read("THREE-LICENSE.txt").toString();

function translate(source) {
  for (const key of Object.keys(dictionary).sort((a, b) => b.length - a.length)) {
    source = source.replaceAll(key, () => dictionary[key]);
  }
  if (/[\u3400-\u9fff]/.test(source)) throw new Error("Missing English translation");
  return source.replace('lang="zh-CN"', 'lang="en"');
}

for (const lang of ["en", "zh"]) {
  const local = name => lang === "en" ? translate(read(name).toString()) : read(name).toString();
  const app = local("app.js").replace("@@CHECKS@@", () => checks);
  const compiled = esbuild.buildSync({
    stdin: { contents: app, resolveDir: __dirname, sourcefile: "app.js" },
    bundle: true, minify: true, write: false, legalComments: "inline", target: "es2021"
  }).outputFiles[0].text;
  const page = local("viewer.html")
    .replace("</head>", () => "<!-- Dealey Plaza · earthwalker17 · https://github.com/earthwalker17/jfk\nScene CC BY 4.0 · Viewer MIT\n" + read("../LICENSE") + "\nThree.js\n" + license + " -->\n</head>")
    .replace("@@POST@@", () => poster)
    .replace("@@JS@@", () => compiled.replace(/<\/script/gi, "<\\/script"))
    .replace("@@GLB@@", () => model);
  const file = lang === "en" ? "Dealey-Viewer.html" : "Dealey-Viewer.zh.html";
  fs.writeFileSync(path.join(out, file), page);
  console.log("Built", file);
}
