import {RunnableLambda} from "@langchain/core/runnables";
const upper=RunnableLambda.from(x=>x.toUpperCase());
const wrap=RunnableLambda.from(x=>"["+x+"]");
console.log(await upper.pipe(wrap).invoke("rag"));
