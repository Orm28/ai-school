import {useState} from "react";
export default function App(){const [n,setN]=useState(0);return <><p>{n}</p><button onClick={()=>setN(x=>x+1)}>+</button></>}
