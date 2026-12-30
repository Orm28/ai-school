const r = await fetch("http://127.0.0.1:3000/echo",{
  method:"POST", headers:{"Content-Type":"application/json"},
  body:JSON.stringify({name:"Dana"})
});
console.log(await r.json());
