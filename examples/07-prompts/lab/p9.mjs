const raw = '{"answer":"hello","sources":["A"]}';
try {
  const x = JSON.parse(raw);
  if(typeof x.answer !== "string" || !Array.isArray(x.sources) || !x.sources.every(s=>typeof s==="string")) throw new Error("bad schema");
  console.log("valid");
} catch { console.log("invalid"); }
