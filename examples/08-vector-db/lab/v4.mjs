const a=[0,0],b=[3,4];
console.log(Math.hypot(...a.map((x,i)=>x-b[i])));
