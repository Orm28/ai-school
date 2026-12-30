const base="http://127.0.0.1:6333";
async function req(path,method="GET",body){
 const r=await fetch(base+path,{method,headers:{"Content-Type":"application/json"},...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok) throw new Error(await r.text());
 return r.json();
}
const r=await req("/collections/course_books/points/query","POST",{query:[1,0],limit:2,with_payload:true,filter:{must:[{key:"team",match:{value:"public"}}]}});
console.log(r.result.points.map(p=>({id:p.id,text:p.payload.text,score:p.score})));
