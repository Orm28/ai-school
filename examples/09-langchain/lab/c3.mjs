import {ChatPromptTemplate} from "@langchain/core/prompts";
const prompt=ChatPromptTemplate.fromMessages([["system","Answer briefly"],["human","Explain {topic}"]]);
const value=await prompt.invoke({topic:"REST"});
console.log(value.toString());
