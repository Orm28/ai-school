import {useState} from "react";
export default function App(){const [name,setName]=useState("");return <><label htmlFor="name">שם</label><input id="name" value={name} onChange={e=>setName(e.target.value)}/><p>שלום {name}</p></>}
