import {useState} from "react";
import "./App.css";
export default function App(){
 const [q,setQ]=useState("");const [result,setResult]=useState(null);
 const [busy,setBusy]=useState(false);const [error,setError]=useState("");
 async function ask(e){
  e.preventDefault();if(!q.trim())return;
  setBusy(true);setError("");setResult(null);
  try{
   const r=await fetch("/api/ask",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q})});
   if(!r.ok)throw new Error("HTTP "+r.status);
   setResult(await r.json());
  }catch(e){setError("לא ניתן לקבל תשובה. בדקו שהשרת רץ. "+e.message)}
  finally{setBusy(false)}
 }
 return <main className="library" dir="rtl">
  <header><p>📚 ספרייה חכמה</p><h1>מה תרצו לדעת?</h1><p>שאלו שאלה על שעות, ספרים או אינטרנט.</p></header>
  <form onSubmit={ask}>
   <label htmlFor="question">השאלה שלכם</label>
   <textarea id="question" value={q} onChange={e=>setQ(e.target.value)} minLength={2} maxLength={500} required/>
   <button disabled={busy}>{busy?"מחפש תשובה…":"שאל את הספרייה"}</button>
  </form>
  {error&&<p role="alert">{error}</p>}
  {result&&<section aria-live="polite"><h2>תשובה</h2><p>{result.answer}</p><small>מצב: {result.mode}</small>
   <h3>מקורות שנשלפו</h3>{result.sources.length?<ul>{result.sources.map(s=><li key={s.id}>[{s.id}] {s.text}</li>)}</ul>:<p>לא נמצאו מקורות</p>}
  </section>}
 </main>
}
