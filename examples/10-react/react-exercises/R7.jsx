import {useState} from "react";
export default function App(){const [q,setQ]=useState("");const [sent,setSent]=useState("");return <form onSubmit={e=>{e.preventDefault();setSent(q)}}><label htmlFor="q">שאלה</label><input id="q" value={q} onChange={e=>setQ(e.target.value)} required/><button>שלח</button><p>{sent}</p></form>}
