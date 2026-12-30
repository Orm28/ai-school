import {useState} from "react";
export default function App(){const [q,setQ]=useState("");const books=["Moon","Sun","Star"];return <><label htmlFor="filter">חיפוש</label><input id="filter" value={q} onChange={e=>setQ(e.target.value)}/><ul>{books.filter(b=>b.toLowerCase().includes(q.toLowerCase())).map(b=><li key={b}>{b}</li>)}</ul></>}
