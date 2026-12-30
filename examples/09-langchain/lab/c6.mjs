import {RunnableLambda} from "@langchain/core/runnables";
const docs=[{pageContent:"Books",metadata:{id:"A"}},{pageContent:"Wi-Fi",metadata:{id:"B"}}];
const retriever=RunnableLambda.from(q=>docs.filter(d=>d.pageContent.toLowerCase().includes(q.toLowerCase())));
console.log(await retriever.invoke("books"));
