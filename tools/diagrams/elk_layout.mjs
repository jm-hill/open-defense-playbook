// Read an ELK JSON graph on stdin, lay it out, and print the result on stdout.
// Called by ddlayout.py. Needs elkjs (npm install in tools/diagrams; see package.json).
import ELK from "elkjs/lib/elk.bundled.js";

const chunks = [];
for await (const c of process.stdin) chunks.push(c);
const graph = JSON.parse(Buffer.concat(chunks).toString("utf8"));
const elk = new ELK();
const out = await elk.layout(graph);
process.stdout.write(JSON.stringify(out));
