import { readdir, readFile } from "node:fs/promises";
import { extname, join } from "node:path";
import { fileURLToPath } from "node:url";

const src = fileURLToPath(new URL("../src", import.meta.url));
const prohibited = [/\bbuy\b/i, /\bsell\b/i, /\bhold\b/i, /\bstrong buy\b/i, /\btarget price\b/i, /\bexpected return\b/i, /\bguaranteed\b/i, /\btrade opportunity\b/i, /\brecommendation\b/i, /\binvest now\b/i, /\blive\b/i, /\breal-time\b/i, /\btrading signal\b/i, /\btrade\b/i, /\bopportunity\b/i, /\brecommended\b/i, /\bconnected\b/i];

async function sourceFiles(directory) {
  const entries = await readdir(directory, {withFileTypes:true});
  const nested = await Promise.all(entries.map((entry) => entry.isDirectory() ? sourceFiles(join(directory, entry.name)) : [join(directory, entry.name)]));
  return nested.flat().filter((file) => [".js", ".jsx"].includes(extname(file)));
}

const matches = [];
for (const file of await sourceFiles(src)) {
  const text = await readFile(file, "utf8");
  for (const pattern of prohibited) if (pattern.test(text)) matches.push(String(file) + ": " + String(pattern));
}
if (matches.length) {
  console.error(matches.join("\n"));
  process.exit(1);
}
console.log("Frontend source compliance check passed.");
