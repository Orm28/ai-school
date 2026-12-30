const base="http://127.0.0.1:6333";
async function req(path,method="GET",body){
 const r=await fetch(base+path,{method,headers:{"Content-Type":"application/json"},...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok) throw new Error(await r.text());
 return r.json();
}
console.log(await req("/collections/course_books/points?wait=true","PUT",{points:[
 {id:1,vector:[1,0],payload:{text:"cat",team:"public"}},
 {id:2,vector:[.9,.1],payload:{text:"dog",team:"public"}},
 {id:3,vector:[0,1],payload:{text:"car",team:"private"}}
]}));
