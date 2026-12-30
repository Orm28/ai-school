function cosine(a,b){
  if(a.length!==b.length) throw new Error("dimension mismatch");
  const denom=Math.hypot(...a)*Math.hypot(...b);
  return denom ? a.reduce((sum,x,i)=>sum+x*b[i],0)/denom : 0;
}
console.log(cosine([1,0],[1,0]));
console.log(cosine([1,0],[0,1]));
