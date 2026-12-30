import {useState} from "react";
export default function App(){const [loading,setLoading]=useState(false);const [answer,setAnswer]=useState("");async function ask(){setLoading(true);await new Promise(r=>setTimeout(r,600));setAnswer("תשובה מדומה");setLoading(false)}return <><button onClick={ask} disabled={loading}>{loading?"טוען...":"שאל"}</button><p role="status">{answer}</p></>}
