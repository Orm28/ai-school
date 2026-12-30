import {ChatPromptTemplate} from "@langchain/core/prompts";
import {RunnableLambda} from "@langchain/core/runnables";
const format=RunnableLambda.from(q=>({question:q,context:"[A] Library closes at 18:00"}));
const prompt=ChatPromptTemplate.fromMessages([["system","Answer only from sources"],["human","Question: {question}\nSources: {context}"]]);
console.log((await format.pipe(prompt).invoke("When does it close?")).toString());
