// Build the standalone English viewer without network dependencies.
const fs = require("node:fs");
const path = require("node:path");
const { gzipSync } = require("node:zlib");
const esbuild = require("esbuild");
const read = name => fs.readFileSync(path.resolve(__dirname, name));
const out = path.resolve(__dirname, "../dist");
fs.mkdirSync(out, { recursive: true });

const model = gzipSync(read("../models/Dealey-1963.glb"), { level: 9 }).toString("base64");
const poster = read("../docs/figures/overview.png").toString("base64");
const checks = read("../data/validation/checks.json").toString();
const license = read("THREE-LICENSE.txt").toString();

const app = read("app.js").toString().replace("@@CHECKS@@", () => checks);
const compiled = esbuild.buildSync({
  stdin: { contents: app, resolveDir: __dirname, sourcefile: "app.js" },
  bundle: true, minify: true, write: false, legalComments: "inline", target: "es2021"
}).outputFiles[0].text;
const page = read("viewer.html").toString()
  .replace("</head>", () => "<!-- Dealey Plaza · earthwalker17 · https://github.com/earthwalker17/jfk\nScene CC BY 4.0 · Viewer MIT\n" + read("../LICENSE") + "\nThree.js\n" + license + " -->\n</head>")
  .replace("@@POST@@", () => poster)
  .replace("@@JS@@", () => compiled.replace(/<\/script/gi, "<\\/script"))
  .replace("@@GLB@@", () => model);
const file = "Dealey-Viewer.html";
fs.writeFileSync(path.join(out, file), page);
console.log("Built", file);
