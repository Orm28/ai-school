const base="http://127.0.0.1:6333";
async function req(path,method="GET",body){
 const r=await fetch(base+path,{method,headers:{"Content-Type":"application/json"},...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok) throw new Error(await r.text());
 return r.json();
}
console.log(await req("/collections/course_books","PUT",{vectors:{size:2,distance:"Cosine"}}));
