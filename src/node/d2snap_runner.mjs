import fs from "fs";
import * as D2Snap from "@webfuse-com/d2snap";

const input = process.argv[2];
const output = process.argv[3];

const html = fs.readFileSync(input, "utf8");

const result = await D2Snap.adaptiveD2Snap(html);

fs.writeFileSync(output, result.html);

console.log("D2Snap complete.");