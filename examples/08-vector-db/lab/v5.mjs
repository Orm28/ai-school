function cosine(a,b){
  if(a.length!==b.length) throw new Error("dimension mismatch");
  const denom=Math.hypot(...a)*Math.hypot(...b);
  return denom ? a.reduce((sum,x,i)=>sum+x*b[i],0)/denom : 0;
}
const docs=[{id:"cat",v:[1,0]},{id:"dog",v:[.9,.1]},{id:"car",v:[0,1]}];
const q=[1,0];
console.log(docs.map(d=>({...d,score:cosine(q,d.v)})).sort((a,b)=>b.score-a.score).slice(0,2).map(d=>d.id));
