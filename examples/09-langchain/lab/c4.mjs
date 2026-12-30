import {RunnableLambda} from "@langchain/core/runnables";
const upper=RunnableLambda.from(x=>x.toUpperCase());
console.log(await upper.invoke("rag"));
