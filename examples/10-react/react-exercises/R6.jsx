import {useState} from "react";
export default function App(){const [show,setShow]=useState(false);return <><label><input type="checkbox" checked={show} onChange={e=>setShow(e.target.checked)}/> הצג תשובה</label>{show&&<p>הספרייה פתוחה</p>}</>}
