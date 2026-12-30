const docs=[{id:1,team:"public"},{id:2,team:"private"},{id:3,team:"public"}];
console.log(docs.filter(d=>d.team==="public").map(d=>d.id));
