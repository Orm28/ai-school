export default function App(){const books=[{id:1,title:"Moon"},{id:2,title:"Sun"},{id:3,title:"Star"}];return <ul>{books.map(b=><li key={b.id}>{b.title}</li>)}</ul>}
