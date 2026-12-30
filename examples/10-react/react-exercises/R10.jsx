import {useState} from "react";
export default function App(){
 const [q,setQ]=useState("");const [answer,setAnswer]=useState("");const [busy,setBusy]=useState(false);
 async function ask(e){e.preventDefault();setBusy(true);setAnswer("");
  try{const r=await fetch("/api/ask",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q})});
   if(!r.ok)throw new Error("HTTP "+r.status);
   const data=await r.json();setAnswer(data.answer);
  }catch(e){setAnswer("תקלה: "+e.message)}finally{setBusy(false)}
 }
 return <main dir="rtl"><h1>שאל את הספרייה</h1><form onSubmit={ask}><label htmlFor="q">שאלה</label><input id="q" value={q} onChange={e=>setQ(e.target.value)} required/><button disabled={busy}>{busy?"טוען...":"שלח"}</button></form><p role="status">{answer}</p></main>
}
