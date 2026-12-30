import {writeFile, readFile} from "node:fs/promises";
await writeFile("note.txt","Hello file","utf8");
console.log(await readFile("note.txt","utf8"));
